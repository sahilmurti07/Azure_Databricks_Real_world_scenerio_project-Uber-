-- Here We made a silver-obt for our project in which we made a one big table through which we can made dimensional model for gold layer in (Dims & Facts) in additional we add a watermark by which streaming not hold for longer time

create or refresh streaming table silver_obt as
SELECT
    
    r.event_id,
    
    r.event_type,
    
    r.event_timestamp,
    
    r.ride_id,
    
    r.booking_timestamp,
    
    r.pickup_timestamp,
    
    r.dropoff_timestamp,
    
    r.distance_km,
    
    r.duration_minutes,
    
    r.fare,
    
    r.ride_status,
    
    c.customer_id,
    
    c.customer_name,
    
    c.email as customer_email,
    
    c.phone as customer_phone,
    
    c.signup_date as customer_signup_date,
    
    c.customer_segment,
    
    d.driver_id,
    
    d.driver_name,
    
    d.rating as driver_rating,
    
    d.joining_date as driver_joining_date,
    
    d.driver_status,
    
    v.vehicle_id,
    
    v.vehicle_model,
    
    v.vehicle_year,
    
    v.capacity as vehicle_capacity,
    
    vt.vehicle_type_id,
    
    vt.vehicle_type,
    
    vt.capacity as vehicle_type_capacity,
    
    pl.location_id as pickup_location_id,
    
    pl.city_id as pickup_city_id,
    
    pl.city as pickup_city,
    
    pl.state as pickup_state,
    
    pl.latitude as pickup_latitude,
    
    pl.longitude as pickup_longitude,
    
    dl.location_id as drop_location_id,
    
    dl.city_id as drop_city_id,
    
    dl.city as drop_city,
    
    dl.state as drop_state,
    
    dl.latitude as drop_latitude,
    
    dl.longitude as drop_longitude,
    
    rt.ride_type_id,
    
    rt.ride_type,
    
    rt.base_fare,
    
    rt.per_km_rate,
    
    pm.payment_method_id,
    
    pm.payment_method
    
FROM 
STREAM
(de_project_catalog.bronze.stg_rides)  watermark booking_timestamp delay of INTERVAL 3 minutes
AS r
LEFT JOIN de_project_catalog.bronze.customers c ON r.customer_id = c.customer_id

LEFT JOIN de_project_catalog.bronze.drivers d ON r.driver_id = d.driver_id

LEFT JOIN de_project_catalog.bronze.vehicles v ON r.vehicle_id = v.vehicle_id

LEFT JOIN de_project_catalog.bronze.vehicle_types vt ON r.vehicle_type_id = vt.vehicle_type_id

LEFT JOIN de_project_catalog.bronze.locations pl ON r.pickup_location_id = pl.location_id

LEFT JOIN de_project_catalog.bronze.locations dl ON r.drop_location_id = dl.location_id

LEFT JOIN de_project_catalog.bronze.ride_types rt ON r.ride_type_id = rt.ride_type_id

LEFT JOIN de_project_catalog.bronze.payment_methods pm ON r.payment_method_id = pm.payment_method_id

