"""Entry point: python main.py [--auto true]"""
import argparse

from racing.game import run


def main():
    parser = argparse.ArgumentParser(description="Self-driving car racing game")
    parser.add_argument("--auto", required=False, default="false",
                        help="'true' to let the autopilot drive")
    args = parser.parse_args()
    run(auto=args.auto.lower() == "true")


if __name__ == "__main__":
    main()
