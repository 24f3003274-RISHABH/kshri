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
        "runs": list((741, 417, 161, 15, 216, 345, 520, 102, 446, 426)),
        "strike_rate": list((154.7, 150.0, 220.5, 95.0, 143.1, 167.5, 136.1, 145.7, 155.4, 147.4)),
        "auction_price_cr": list((15.0, 16.0, 12.0, 12.0, 15.0, 8.0, 17.0, 15.0, 16.0, 8.0))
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
        "revenue_cr": list((8320, 2500, 4450, 2473, 11247, 12114, 3145, 5064, 5427, 1250)),
        "valuation_cr": list((64000, 62000, 41500, 53000, 89000, 185000, 25000, 100000, 41000, 46000)),
        "profitable": ["Yes", "Yes", "No", "No", "No", "Yes", "Yes", "No", "Yes", "No"]
    })

def load_messy():
    """Load a deliberately messy dataset to test roast(), vibe_check(), and auto_clean()."""
    return DataFrame({
        "name": ["Rishabh", "Aman", "Riya", "Kabir"],
        "age": ["22", "25", None, "29"],
        "salary": list((65000, None, 82000, 950000))
    })
