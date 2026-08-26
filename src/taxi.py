from src.db import query_df


def get_hourly_fare(hour: int):
    return query_df(f"""
        SELECT
            toHour(pickup_datetime) AS hour,
            count() AS trips,
            avg(fare_amount) AS avg_fare,
            avg(trip_distance) AS avg_distance
        FROM nyc_taxi.trips_small
        WHERE toHour(pickup_datetime) = {hour}
          AND trip_distance > 0
          AND fare_amount > 0
        GROUP BY hour
    """)