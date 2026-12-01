#!/usr/bin/env python3
"""Validate Isla's contracts: every JSON Schema compiles (2020-12), every $ref resolves,
every canonical example validates, recorded AG-UI streams validate event by event,
and both OpenAPI files validate against the official OpenAPI 3.1 schema (vendor/oas-3.1)
with resolvable references and no stray keys.

Usage: python3 -I docs/contracts/check_contracts.py   (from the repo root)
Needs: jsonschema >= 4.18, referencing, PyYAML. Wired into `make check` in M0.
"""
import json
import pathlib
import re
import sys

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

ROOT = pathlib.Path(__file__).resolve().parent
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


# 1. Load and compile schemas
schemas = {}
for path in sorted(ROOT.rglob("*.schema.json")):
    try:
        doc = json.loads(path.read_text())
        Draft202012Validator.check_schema(doc)
        schemas[path.name] = doc
    except Exception as exc:  # noqa: BLE001
        fail(f"{path.relative_to(ROOT)}: {exc}")

registry = Registry().with_resources(
    (doc["$id"], Resource.from_contents(doc)) for doc in schemas.values()
)


def validator_for(name: str, pointer: str = "") -> Draft202012Validator:
    base = schemas[name]
    schema = {"$ref": base["$id"] + ("#" + pointer if pointer else "")}
    return Draft202012Validator(schema, registry=registry, format_checker=Draft202012Validator.FORMAT_CHECKER)


def walk_refs(node, where):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "$ref" and isinstance(v, str):
                yield where, v
            else:
                yield from walk_refs(v, where)
    elif isinstance(node, list):
        for v in node:
            yield from walk_refs(v, where)


# 2. Every $ref in every schema resolves
for name, doc in schemas.items():
    resolver = registry.resolver(base_uri=doc["$id"])
    for _, ref in walk_refs(doc, name):
        try:
            resolver.lookup(ref)
        except Exception as exc:  # noqa: BLE001
            fail(f"{name}: unresolved $ref {ref}: {exc}")

# 3. Examples
EXAMPLE_MAP = {
    "task-contract.": ("task-contract.schema.json", ""),
    "context-envelope.": ("context-envelope.schema.json", ""),
    "agent-result.": ("agent-result.schema.json", ""),
    "tool-decision.": ("tools.schema.json", "/$defs/ToolDecision"),
    "domain-event.": ("domain-event.schema.json", ""),
    "execution-event.": ("execution-event.schema.json", ""),
    "analytics-event.": ("analytics-event.schema.json", ""),
}
count = 0
for path in sorted(ROOT.rglob("examples/*.json")):
    target = next((v for k, v in EXAMPLE_MAP.items() if path.name.startswith(k)), None)
    if not target:
        fail(f"{path.relative_to(ROOT)}: no schema mapping")
        continue
    data = json.loads(path.read_text())
    for err in validator_for(*target).iter_errors(data):
        fail(f"{path.relative_to(ROOT)}: {err.json_path}: {err.message[:200]}")
    count += 1

# 4. Recorded AG-UI streams
agui = validator_for("agui-event.schema.json")
custom = validator_for("custom-events.schema.json")
for path in sorted(ROOT.rglob("examples/*.sse")):
    last_id = 0
    for block in path.read_text().split("\n\n"):
        lines = [l for l in block.splitlines() if l and not l.startswith("#") and not l.startswith(":")]
        if not lines:
            continue
        fields = dict(l.split(": ", 1) for l in lines)
        seq = int(fields["id"])
        if seq != last_id + 1:
            fail(f"{path.name}: sequence gap at id {seq}")
        last_id = seq
        event = json.loads(fields["data"])
        if fields["event"] != event["type"]:
            fail(f"{path.name} id {seq}: SSE event name differs from type")
        for err in agui.iter_errors(event):
            fail(f"{path.name} id {seq}: {err.json_path}: {err.message[:200]}")
        if event["type"] == "CUSTOM":
            for err in custom.iter_errors({"name": event["name"], "value": event["value"]}):
                fail(f"{path.name} id {seq} custom: {err.json_path}: {err.message[:200]}")
        count += 1
    if ("workspace-stream" in path.name or "group-chat" in path.name) and re.search(r'"spend_ceiling"|620\.00|"SuggestedCondition"|"personal"', path.read_text()):
        fail(f"{path.name}: private value or personal memory on a non-owner or group stream")

# 5. OpenAPI files
for spec_name in ("openapi.yaml", "research-openapi.yaml"):
    spec_path = ROOT / spec_name
    if not spec_path.exists():
        fail(f"{spec_name}: missing")
        continue
    spec = yaml.safe_load(spec_path.read_text())
    if not str(spec.get("openapi", "")).startswith("3.1"):
        fail(f"{spec_name}: not OpenAPI 3.1")
    op_ids = set()
    for p, item in spec.get("paths", {}).items():
        params_in_path = set(re.findall(r"{(\w+)}", p))
        for method, op in item.items():
            if method == "parameters":
                continue
            oid = op.get("operationId")
            if not oid or oid in op_ids:
                fail(f"{spec_name} {method.upper()} {p}: missing or duplicate operationId {oid}")
            op_ids.add(oid)
            if "responses" not in op:
                fail(f"{spec_name} {oid}: no responses")
            declared = {prm.get("name") for prm in item.get("parameters", []) + op.get("parameters", []) if isinstance(prm, dict) and prm.get("in") == "path"}
            declared |= {prm["$ref"].split("/")[-1] for prm in item.get("parameters", []) + op.get("parameters", []) if isinstance(prm, dict) and "$ref" in prm}
            missing = {x for x in params_in_path if x not in declared and x[0].upper() + x[1:] not in declared and x + "Path" not in declared}
            if missing:
                fail(f"{spec_name} {oid}: path params not declared: {missing}")
    for schema_name, schema in spec.get("components", {}).get("schemas", {}).items():
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:  # noqa: BLE001
            fail(f"{spec_name} components.schemas.{schema_name}: {exc}")
    # resolve every $ref
    for _, ref in walk_refs(spec, spec_name):
        file_part, _, pointer = ref.partition("#")
        doc = spec if not file_part else json.loads((ROOT / file_part).read_text())
        node = doc
        for token in [t for t in pointer.split("/") if t]:
            token = token.replace("~1", "/").replace("~0", "~")
            if not isinstance(node, dict) or token not in node:
                fail(f"{spec_name}: unresolved $ref {ref}")
                break
            node = node[token]
    # official OpenAPI 3.1 schema (vendored) and stray keys from unquoted commas in flow-style YAML
    vend = ROOT / "vendor" / "oas-3.1"
    oas = {n: yaml.safe_load((vend / f"{n}.yaml").read_text()) for n in ("schema", "dialect", "meta", "schema-base")}
    oas_reg = Registry().with_resources((d["$id"], Resource.from_contents(d, default_specification=DRAFT202012)) for d in oas.values())
    for err in Draft202012Validator(oas["schema-base"], registry=oas_reg).iter_errors(spec):
        fail(f"{spec_name}: OAS 3.1: {list(err.absolute_path)}: {err.message[:200]}")

    def stray(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                if v is None and isinstance(k, str) and " " in k:
                    fail(f"{spec_name}: stray key {k!r} at {'/'.join(map(str, path))} (quote the value)")
                stray(v, path + [k])
        elif isinstance(node, list):
            for i, v in enumerate(node):
                stray(v, path + [i])
    stray(spec, [])
    print(f"{spec_name}: {len(op_ids)} operations")

print(f"{len(schemas)} schemas, {count} examples and stream events checked")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("OK")
