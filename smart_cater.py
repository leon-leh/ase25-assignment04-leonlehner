import argparse
import sys
from pathlib import Path
from typing import List

from data import (
    SAMPLE_DATA_PATH,
    build_meal_index,
    ensure_sample_data,
    find_meal_by_name,
    load_meals,
)
from formatting import bullet_list, format_table


def init_sample_data(args: argparse.Namespace) -> int:
    path = Path(args.path)
    created = not path.exists()
    ensure_sample_data(path)
    if created:
        print(f"Sample data created at: {path}")
    else:
        print(f"Sample data already exists at: {path}")
    return 0


def list_meals(args: argparse.Namespace) -> int:
    meals = load_meals(Path(args.path))
    rows = [(m.id, m.name, m.category) for m in meals]
    print(format_table(["ID", "Meal", "Category"], rows))
    print(f"Total meals: {len(meals)}")
    return 0


def show_ingredients(args: argparse.Namespace) -> int:
    meals = load_meals(Path(args.path))

    meal = None
    if args.meal_id:
        index = build_meal_index(meals)
        meal = index.get(args.meal_id)
        if meal is None:
            print(
                f"Unknown meal id '{args.meal_id}'"
                f"Run 'smartcater list-meals' to see available IDs.",
                file=sys.stderr,
            )
            return 2
    else:
        exact, partial = find_meal_by_name(meals, args.name)
        meal = exact
        if meal is None:
            if not partial:
                print(
                    f"No meal found matching '{args.name}'"
                    f"Run 'smartcater list-meals' to see all meals",
                    file=sys.stderr,
                )
                return 2
            print(f"No exact match for '{args.name}'. Did you mean one of these?")
            rows = [(m.id, m.name, m.category) for m in partial]
            print(format_table(["ID", "Meal", "Category"], rows))
            print("Use: smartcater show-ingredients --meal-id <ID>")
            return 1

    print(f"{meal.name}  [{meal.id}]")
    print(f"Category: {meal.category}")
    print()
    lines: List[str] = []
    for ing in meal.ingredients:
        qty = int(ing.quantity) if ing.quantity.is_integer() else ing.quantity
        base = f"{qty} {ing.unit} — {ing.name}"
        lines.append(base)

    print("Ingredients:")
    print(bullet_list(lines))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    
    parser.add_argument(
        "--path",
        default=str(SAMPLE_DATA_PATH),
        help="Path to the data JSON file",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init-sample-data", help="Create sample data JSON if missing")
    p_init.set_defaults(func=init_sample_data)

    p_list = sub.add_parser("list-meals", help="List all meals")
    p_list.set_defaults(func=list_meals)

    p_show = sub.add_parser(
        "show-ingredients",
        help="Show the ingredient list for a meal (by --meal-id or --name).",
    )
    group = p_show.add_mutually_exclusive_group(required=True)
    group.add_argument("--meal-id", help="Meal ID, e.g. M-001")
    group.add_argument("--name", help="Meal name (exact match preferred)")
    p_show.set_defaults(func=show_ingredients)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
