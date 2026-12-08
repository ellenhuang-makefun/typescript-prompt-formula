import os

PARTS = [
    "Build {APP} for {USER} on {STACK}; {DONE-WHEN}. ",
    "One pass, no questions; max 3 assumptions, strictest wins. ",
    "Non-negotiable: strict + noUncheckedIndexedAccess ",
    "+ verbatimModuleSyntax. ",
    "Ban any, as-casts, non-null !, eslint-disable, ",
    "empty catch, TODO, stub, @ts-expect-error/@ts-ignore. ",
    "Parse boundaries (JSON/env/params) from unknown ",
    "via schema once; inside: discriminated unions ",
    "+ assertNever switches. ",
    "Failures return Result<T,NamedError>; throw only bugs. ",
    "AbortController timeout on every fetch; ",
    "no floating promises. ",
    "Inject clock/seed/ids (deterministic tests). ",
    "Pin exact versions + lockfile; justify new deps. ",
    "Tests: unit pure logic, contract per route/flow, ",
    "Playwright smoke. ",
    "Verify in order; repair causes, gates stay fixed: ",
    "clean install, tsc --noEmit, lint (zero warnings), ",
    "test, build, smoke. ",
    'Proof before "shipped": each command + exit code ',
    "+ last lines, run command, env vars. ",
    "Red gate, no ship. ",
    "Variants: API status table; CLI exit codes + help; ",
    "UI keyboard/a11y.",
]


def entry_text():
    return "".join(PARTS) + "\n"


def main():
    text = entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
