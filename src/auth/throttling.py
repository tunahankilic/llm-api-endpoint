import time
from loguru import logger
from collections import defaultdict
from fastapi import HTTPException, status


AUTH_RATE_LIMIT = 5
AUTH_TIME_WINDOW_SECONDS = 60

GLOBAL_RATE_LIMIT = 3  # Max requests per user
GLOBAL_TIME_WINDOW_SECONDS = 60  # Time window in seconds (e.g., 60 seconds = 1 minute)
# In-memory store for user requests
user_requests = defaultdict(list)

def apply_rate_limit(user_id: str):
    current_time = time.time()

    if user_id == "global_unauthenticated_user":
        rate_limit = GLOBAL_RATE_LIMIT
        time_window = GLOBAL_TIME_WINDOW_SECONDS
    else:
        rate_limit = AUTH_RATE_LIMIT
        time_window = AUTH_TIME_WINDOW_SECONDS

    user_requests[user_id] = [
        t for t in user_requests[user_id] if t > current_time - time_window
    ] # Remove outdated requests

    if len(user_requests[user_id]) >= rate_limit:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests. Please try again later."
        )
    else:
        current_usage = len(user_requests[user_id]) + 1
        logger.info(f"User {user_id}: {current_usage}/{rate_limit} requests in the last {time_window} seconds.")
    
    user_requests[user_id].append(current_time)
    return True