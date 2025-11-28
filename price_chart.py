import matplotlib.pyplot as plt
from reader import read_urls
import matplotlib.dates as mdates
from sqlite_manager import get_price_history
from datetime import timedelta

# Price chart ranging from 30-365
def plot_price_history(url):
    dates, prices = get_price_history(url)
    # No data
    if not dates:
        print("No data to plot!")
        return
    # Limit to max 365 days (most recent ones)
    if len(dates) > 365:
        dates = dates[-365:]
        prices = prices[-365:]

    # Create plot
    plt.figure(figsize=(12, 6))
    plt.plot(dates, prices, '-', linewidth=2, markersize=4)

    # Show prices on points
    important_indices = set()
    # Always show first and last points
    important_indices.add(0)
    important_indices.add(len(dates) - 1)

    # Show min and max prices
    important_indices.add(prices.index(min(prices)))
    important_indices.add(prices.index(max(prices)))

    for i in sorted(important_indices):
        plt.annotate(
            f'€{prices[i]:.2f}',
                (dates[i], prices[i]),
            xytext = (5, 5),
            textcoords = 'offset points',
            fontsize = 8,
            alpha = 1
        )

    # left and right limits
    start_date = dates[0]
    end_date = dates[-1]
    current_span = end_date - start_date
    min_span = timedelta(days=14)  # minimum width of visible window
    if current_span < min_span:
        end_date = start_date + min_span
    end_date += timedelta(days=1)
    plt.xlim(start_date, end_date)
    # X-axis formatting
    ax = plt.gca()
    ax.xaxis.set_major_locator(
        mdates.DayLocator(interval=max(1, len(dates) // 20))
    )
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    # labeling and formatting
    plt.title('Price History', fontsize=14, pad=20)
    plt.ylabel('Price (€)')
    plt.grid(True, alpha=0.3)
    plt.gcf().autofmt_xdate()
    plt.tight_layout()
    plt.show()

# Example usage and testing
if __name__ == "__main__":

    # Test with a specific URL from your file
    url_queue = read_urls("url.txt")
    url_queue.get()
    test_url = url_queue.get()
    # Plot single product
    plot_price_history(test_url)