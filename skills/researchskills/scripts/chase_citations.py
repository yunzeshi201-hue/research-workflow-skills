"""Collect one-hop candidate citation edges from the OpenAlex works index."""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode, urlsplit
from urllib.request import Request, urlopen


API = "https://api.openalex.org"
WORK_FIELDS = "id,doi,display_name,publication_year,type,is_retracted"


class LookupFailed(Exception):
    """An API request failed without returning usable citation data."""


def normalize_seed(value):
    """Accept a DOI, DOI URL, or OpenAlex work ID."""
    seed = value.strip()
    parsed = urlsplit(seed)
    if parsed.scheme in {"http", "https"} and parsed.hostname in {
        "doi.org", "dx.doi.org", "openalex.org",
    }:
        seed = unquote(parsed.path.lstrip("/"))
    if seed.lower().startswith("doi:"):
        seed = seed[4:]
    if re.fullmatch(r"10\.\d{4,9}/\S+", seed):
        return f"doi:{seed.lower()}"
    if re.fullmatch(r"W\d+", seed, re.IGNORECASE):
        return seed.upper()
    raise argparse.ArgumentTypeError("expected a DOI or an OpenAlex work ID (W...)")


def request_json(url):
    headers = {"Accept": "application/json", "User-Agent": "researchskills-citation-chase/1"}
    key = os.getenv("OPENALEX_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"
    request = Request(url, headers=headers)
    try:
        with urlopen(request, timeout=12) as response:
            payload = json.load(response)
    except HTTPError as err:
        raise LookupFailed(f"HTTP {err.code}") from err
    except (URLError, OSError, ValueError) as err:
        raise LookupFailed(f"request failed ({type(err).__name__})") from err
    if not isinstance(payload, dict):
        raise LookupFailed("expected a JSON object")
    return payload


def work_id(value):
    identifier = value.rsplit("/", 1)[-1] if isinstance(value, str) else ""
    return identifier if re.fullmatch(r"W\d+", identifier) else None


def search(seeds, limit, fetch=request_json):
    works = {}
    edges = {}
    runs = []
    for seed in dict.fromkeys(seeds):
        run = {"input": seed, "queries": {}, "errors": {}}
        runs.append(run)
        search_seed(seed, limit, fetch, run, works, edges)
    return {
        "source": "OpenAlex",
        "queried_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "one_hop_limit_per_direction_per_seed": limit,
        "seeds": runs,
        "works": list(works.values()),
        "edges": list(edges.values()),
    }


def search_seed(seed, limit, fetch, run, works, edges):
    def query(label, path, **parameters):
        url = f"{API}{path}?{urlencode(parameters)}"
        run["queries"][label] = url
        try:
            return fetch(url)
        except LookupFailed as err:
            run["errors"][label] = str(err)
            return {}

    def register(work):
        identifier = work_id(work.get("id"))
        if not identifier:
            return None
        key = f"https://openalex.org/{identifier}"
        works.setdefault(key, {}).update(work)
        return key

    def add_edge(citing, cited, direction):
        if not citing or not cited or citing == cited:
            return
        edge = edges.setdefault((citing, cited), {
            "citing_id": citing,
            "cited_id": cited,
            "verification_status": "index_candidate",
            "discovered_by": [],
        })
        discovery = {"seed": seed, "direction": direction}
        if discovery not in edge["discovered_by"]:
            edge["discovered_by"].append(discovery)

    record = query("seed", f"/works/{quote(seed, safe=':/')}",
                   select=f"{WORK_FIELDS},referenced_works,cited_by_count")
    seed_key = register({k: v for k, v in record.items()
                         if k not in {"referenced_works", "cited_by_count"}})
    seed_id = work_id(record.get("id"))
    if not seed_id:
        run["errors"].setdefault("seed", "OpenAlex work ID missing from response")
        return
    run["work"] = seed_key
    raw_references = record.get("referenced_works")
    if not isinstance(raw_references, list):
        run["errors"]["backward"] = "reference index list missing from seed response"
        raw_references = []
    references = list(dict.fromkeys(
        identifier for raw in raw_references
        if (identifier := work_id(raw))
    ))
    selected = references[:limit]
    run["backward"] = {
        "indexed_count": len(references), "returned_count": len(selected),
        "limited": len(references) > limit,
    }
    if selected:
        result = query("backward", "/works", filter="ids.openalex:" + "|".join(selected),
                       per_page=len(selected), select=WORK_FIELDS)
        listed = result.get("results")
        if not isinstance(listed, list):
            run["errors"].setdefault("backward", "works list missing from response")
            listed = []
        enriched = {work_id(work.get("id")): work for work in listed}
        run["backward"]["without_metadata"] = len(set(selected) - enriched.keys())
        for identifier in selected:
            work = enriched.get(identifier, {"id": f"https://openalex.org/{identifier}"})
            add_edge(seed_key, register(work), "backward")

    result = query("forward", "/works", filter=f"cites:{seed_id}",
                   sort="publication_date:desc", per_page=limit, select=WORK_FIELDS)
    incoming = result.get("results")
    if not isinstance(incoming, list):
        run["errors"].setdefault("forward", "works list missing from response")
        return
    count = result.get("meta", {}).get("count")
    run["forward"] = {
        "indexed_count": count, "returned_count": len(incoming),
        "limited": count > limit if isinstance(count, int) else None,
    }
    for work in incoming:
        add_edge(register(work), seed_key, "forward")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=normalize_seed, nargs="+", help="DOI or OpenAlex work ID")
    parser.add_argument("--limit", type=int, default=60, choices=range(1, 101), metavar="1-100",
                        help="maximum candidate works per seed in each direction (default 60)")
    arguments = parser.parse_args()
    result = search(arguments.seeds, arguments.limit)
    sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    return int(any(seed["errors"] for seed in result["seeds"]))


if __name__ == "__main__":
    raise SystemExit(main())
