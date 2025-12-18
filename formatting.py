from typing import Iterable, List, Sequence


def format_table(headers: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    """Render output table"""
    cols = len(headers)
    widths = [len(str(h)) for h in headers]
    for r in rows:
        for i in range(cols):
            widths[i] = max(widths[i], len(str(r[i])))

    def line(char: str = "-") -> str:
        return "+" + "+".join((char * (w + 2)) for w in widths) + "+"

    def row(values: Sequence[str]) -> str:
        cells = [f" {str(values[i]).ljust(widths[i])} " for i in range(cols)]
        return "|" + "|".join(cells) + "|"

    out: List[str] = []
    out.append(line("-"))
    out.append(row(headers))
    out.append(line("="))
    for r in rows:
        out.append(row([str(x) for x in r]))
        out.append(line("-"))
    return "\n".join(out)


def bullet_list(items: Iterable[str], indent: int = 2) -> str:
    prefix = " " * indent + "- "
    return "\n".join(prefix + str(i) for i in items)
