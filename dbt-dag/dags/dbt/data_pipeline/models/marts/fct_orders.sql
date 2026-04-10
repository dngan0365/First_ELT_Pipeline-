SELECT
    orders.*,
    init_order_items_summary.gross_item_sales_amount,
    init_order_items_summary.item_discount_amount
FROM {{ ref('stg_tpch_orders') }} AS orders 
JOIN {{ ref('init_order_items_summary') }} AS init_order_items_summary
    ON orders.order_key = init_order_items_summary.order_key
ORDER BY order_date