# Airline Operations Analytics — Power BI Dashboard

An end-to-end SQL + Power BI dashboard analyzing 1,000 flights across OTP, delays, route profitability, and fleet utilization.

## Key Metrics
- **Total Flights:** 1,000 (785 On-Time | 194 Delayed | 21 Cancelled)
- **On-Time Performance (OTP):** 80.18%
- **Average Departure Delay:** 17.12 mins
- **Average Load Factor:** 88.34%
- **Total Revenue:** ₹92.1 Cr

## Dashboard Preview
![Executive Overview](screenshots/page1_executive_overview.jpeg)
![Route & Fleet Performance](screenshots/page2_route_fleet.jpeg)
![Delay Causes](screenshots/page3_delay_causes.jpeg)

## How to Run & Refresh Live from Database
1. Run `database/schema_and_seed.sql` in your SQL database.
2. Run `database/analytics_views.sql` to create the 5 reporting views.
3. Open `powerbi/Airline_Operations_Dashboard.pbix` in Power BI Desktop.
4. Go to **Transform data → Data source settings → Change Source** and point to your local database server.
5. Click **Refresh** to pull live query updates.