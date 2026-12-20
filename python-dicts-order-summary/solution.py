def summarize_orders(orders: list) -> dict:
    """
    `orders` is a list of order dictionaries. Each has the form
      {"customer": <string>, "items": {<sku string>: <quantity int>, ...}}
    The "items" dictionary may be empty. Some orders may be for
    the same customer, and different orders may include the same
    sku.

    Return a dictionary with exactly these keys:

      "units_by_customer": dict mapping each customer to the
          total quantity across ALL of that customer's orders.
          A customer whose orders are all empty is still
          present, with 0.
      "units_by_sku": dict mapping each sku to its total
          quantity across all orders.
      "top_sku": the sku with the largest total quantity. If
          several tie, the one that is alphabetically first. If
          there are no skus at all, None.
      "customers_by_sku": dict mapping each sku to a SORTED list
          of the distinct customers who ordered it (each
          customer listed once).
      "customers_by_initial": dict mapping the UPPERCASE first
          letter of each customer to a SORTED list of the
          distinct customers with that initial. Customers with
          an empty string as their label are ignored here.

    `orders` and everything inside it must not be modified, and
    no list in the result may be shared between two keys.
    """
    units_by_customer = {}
    units_by_sku = {}
    customers_by_sku = {}
    customers_by_initial = {}

    for order in orders:
        cust = order["customer"]
        items = order["items"]

        units_by_customer[cust] = units_by_customer.get(cust, 0)

        if cust:
            initial = cust[0].upper()
            initial_list = customers_by_initial.setdefault(initial, [])
            if cust not in initial_list:
                initial_list.append(cust)

        for sku, quant in items.items():
            units_by_customer[cust] += quant
            units_by_sku[sku] = units_by_sku.get(sku, 0) + quant

            sku_list = customers_by_sku.setdefault(sku, [])
            if cust not in sku_list:
                sku_list.append(cust)

    for cust_list in customers_by_sku.values():
        cust_list.sort()

    for cust_list in customers_by_initial.values():
        cust_list.sort()

    if not units_by_sku:
        top_sku = None
    else:
        alphabetical_skus = sorted(units_by_sku.keys())
        top_sku = max(alphabetical_skus, key=units_by_sku.get)

    return {
        "units_by_customer": units_by_customer,
        "units_by_sku": units_by_sku,
        "top_sku": top_sku,
        "customers_by_sku": customers_by_sku,
        "customers_by_initial": customers_by_initial,
    }
