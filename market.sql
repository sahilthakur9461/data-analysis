-- Source values in thousands of dollars. Compare like-for-like markets.
CREATE VIEW annual AS
WITH totals AS (
 SELECT Year, Line, SUM(PremiumK) AS premium_k FROM market GROUP BY Year, Line
), growth AS (
 SELECT *, LAG(premium_k) OVER(PARTITION BY Line ORDER BY Year) AS prior_k FROM totals
)
SELECT *, premium_k - prior_k AS increase_k, 1.0*premium_k/prior_k-1 AS yoy,
 1.0*premium_k/SUM(premium_k) OVER(PARTITION BY Year) AS mix
FROM growth ORDER BY Year,Line;

CREATE VIEW states AS
WITH amounts AS (
 SELECT State, SUM(CASE WHEN Year=2025 THEN PremiumK ELSE 0 END) AS current_k,
 SUM(CASE WHEN Year=2024 THEN PremiumK ELSE 0 END) AS prior_k
 FROM market GROUP BY State
)
SELECT *, current_k-prior_k AS increase_k, 1.0*current_k/prior_k-1 AS yoy,
 RANK() OVER(ORDER BY current_k DESC) AS size_rank,
 RANK() OVER(ORDER BY current_k-prior_k DESC) AS growth_rank,
 1.0*current_k/SUM(current_k) OVER() AS share
FROM amounts ORDER BY size_rank;

CREATE VIEW occupancy AS
SELECT Activity,BuildingsK,AreaM,1000.0*AreaM/BuildingsK AS mean_sqft,
 1.0*AreaM/SUM(AreaM) OVER() AS area_share FROM buildings ORDER BY AreaM DESC;

CREATE VIEW loss_trend AS
SELECT Coverage, Ratio2024-ChangePP/100.0 AS implied_2023, Ratio2024, ChangePP
FROM underwriting ORDER BY ChangePP;
