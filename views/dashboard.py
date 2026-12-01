"""Network overview and shortcuts."""
import streamlit as st
from views.common import (availability_counts, confirm_replace, map_panel,
                          metrics, navigate, page)


def render(ws):
    """Show the active network, its availability and shortcuts to common actions."""
    page("Network dashboard", "Monitor your delivery network and plan a journey.")
    counts = availability_counts(ws.network, ws.graph, getattr(ws, "readings", None))
    metrics([("Locations", counts["Locations"]), ("Roads", counts["Roads"]),
             ("Open roads", counts["Open roads"]),
             ("Unavailable roads", counts["Unavailable roads"]),
             ("Network distance", f"{sum(r.distance_km for r in ws.network.roads.values()):g} km")])
    st.caption("Unavailable roads include manual closures, weather holds and unverified readings.")
    map_col, actions = st.columns([3, 1], gap="large")
    with map_col:
        st.subheader("Delivery network")
        map_panel(ws)
    with actions:
        st.subheader("Quick actions")
        for title, target, icon in [("Calculate route", "Route Planner", "route"),
                                    ("Plan deliveries", "Priority Deliveries", "local_shipping"),
                                    ("Add location", "Manage Locations", "add_location_alt"),
                                    ("Add road", "Manage Roads", "add_road")]:
            st.button(title, icon=f":material/{icon}:", width="stretch",
                      type="primary" if target == "Route Planner" else "secondary",
                      on_click=navigate, args=(target,))
        st.divider()
        if st.button("Load sample network", width="stretch"):
            confirm_replace(ws, True)
        st.caption("The Colombo sample uses illustrative coordinates and road distances.")
