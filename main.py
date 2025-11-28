
from orchestrator import price_track
from price_chart import plot_price_history
import argparse


def main():
    parser = argparse.ArgumentParser(description='Amazon Price Tracker')
    parser.add_argument('--scrape', action='store_true', help='Run price scraping')
    parser.add_argument('--history', type=str, help='Plot price history for specific URL')

    args = parser.parse_args()

    if args.history:
        plot_price_history(args.history)
    else:
        # Default behavior - run scraping
        print("Running price scraping...")
        price_track()

if __name__ == "__main__":
    main()