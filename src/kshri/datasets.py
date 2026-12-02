from .core import DataFrame

def load_ipl():
    """Load a built-in IPL player & team performance dataset as a kshri.DataFrame."""
    return DataFrame({
        "player": [
            "Virat Kohli", "Rohit Sharma", "MS Dhoni", "Jasprit Bumrah",
            "Hardik Pandya", "Suryakumar Yadav", "KL Rahul", "Rashid Khan",
            "Rishabh Pant", "Shubman Gill"
        ],
        "team": [
            "RCB", "MI", "CSK", "MI",
            "MI", "MI", "LSG", "GT",
            "DC", "GT"
        ],
        "runs":,
        "strike_rate": [154.7, 150.0, 220.5, 95.0, 143.1, 167.5, 136.1, 145.7, 155.4, 147.4],
        "auction_price_cr": [15.0, 16.0, 12.0, 12.0, 15.0, 8.0, 17.0, 15.0, 16.0, 8.0]
    })

def load_startups():
    """Load an Indian tech startups valuation & revenue dataset as a kshri.DataFrame."""
    return DataFrame({
        "startup": [
            "Zerodha", "Razorpay", "Zepto", "CRED",
            "Swiggy", "Zomato", "Groww", "PhonePe",
            "Lenskart", "Postman"
        ],
        "city": [
            "Bengaluru", "Bengaluru", "Mumbai", "Bengaluru",
            "Bengaluru", "Gurugram", "Bengaluru", "Bengaluru",
            "Gurugram", "Bengaluru"
        ],
        "revenue_cr":,
        "valuation_cr":,
        "profitable": ["Yes", "Yes", "No", "No", "No", "Yes", "Yes", "No", "Yes", "No"]
    })

def load_messy():
    """Load a deliberately messy dataset to test roast(), vibe_check(), and auto_clean()."""
    return DataFrame({
        "name": ["Rishabh", "Aman", "Riya", "Kabir"],
        "age": ["22", "25", None, "29"],
        "salary": [65000, None, 82000, 950000]
    })
