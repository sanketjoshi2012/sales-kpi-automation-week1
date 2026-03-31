-- Total deals, won deals, win rate
SELECT
  COUNT(*) AS total_deals,
  SUM(CASE WHEN status = 'won' THEN 1 ELSE 0 END) AS won_deals,
  ROUND(
    100.0 * SUM(CASE WHEN status = 'won' THEN 1 ELSE 0 END) / COUNT(*),
    2
  ) AS win_rate_pct
FROM deals;

-- Won revenue by region
SELECT
  region,
  SUM(deal_value) AS won_revenue
FROM deals
WHERE status = 'won'
GROUP BY region
ORDER BY won_revenue DESC;

-- Won revenue by owner
SELECT
  owner,
  SUM(deal_value) AS won_revenue
FROM deals
WHERE status = 'won'
GROUP BY owner
ORDER BY won_revenue DESC;
