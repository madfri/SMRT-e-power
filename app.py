import streamlit as st
import json
import os
from pathlib import Path
from PIL import Image

st.set_page_config(
    page_title="SMRT e-Power HV Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

STATION_NAMES = {
    "ADM": "Admiralty",
    "AKO": "Ang Mo Kio",
    "ALJ": "Aljunied",
    "AMK": "Ang Mo Kio",
    "BBT": "Bukit Batok",
    "BDI": "Bedok",
    "BDK": "Bukit Panjang",
    "BDL": "Braddell",
    "BGB": "Buona Vista",
    "BGS": "Bugis",
    "BNL": "Boon Lay",
    "BNV": "Boon Lay (BNV)",
    "BSD": "Bedok South",
    "BSH": "Bishan",
    "CCK": "Choa Chu Kang",
    "CGA": "Changi Airport",
    "CGO": "Changi",
    "CHD": "Chinatown",
    "CKO": "Canberra",
    "CLE": "Clementi",
    "CNG": "Chinese Garden",
    "COM": "Commonwealth",
    "CPO": "Canberra (CPO)",
    "CBR": "Canberra",
    "CWO": "Chinese Garden (CWO)",
    "DBG": "Dhoby Ghaut",
    "DLO": "Dover",
    "DVR": "Dover",
    "EUN": "Eunos",
    "GCL": "Geylang",
    "JKN": "Jurong East",
    "JPO": "Joo Koon",
    "JUR": "Jurong East",
    "KAL": "Kallang",
    "KDO": "Kranji",
    "KEM": "Kembangan",
    "KRJ": "Kranji",
    "KTB": "Khatib",
    "LKO": "Lavender",
    "LKS": "Lakeside",
    "LVR": "Lavender",
    "MHQ": "Marina HQ?",
    "MRB": "Marina Bay",
    "MSL": "Marsiling",
    "MSP": "Marina South Pier",
    "NEW": "Newton",
    "NOV": "Novena",
    "ORC": "Orchard",
    "OTP": "Outram Park",
    "PNR": "Pioneer",
    "PSR": "Pasir Ris",
    "PYL": "Paya Lebar",
    "QUE": "Queenstown",
    "RDH": "Redhill",
    "RFP": "Raffles Place",
    "SBO": "Sengkang",
    "SBW": "Sembawang",
    "SFI": "Simei",
    "SIM": "Simei",
    "SOM": "Somerset",
    "SRO": "Sengkang",
    "SSO": "Sengkang",
    "SUO": "Sumang",
    "TAM": "Tampines",
    "TAP": "Toa Payoh",
    "TCR": "Tiong Bahru",
    "TDI": "Tuas Depot Intake",
    "TIB": "Tiong Bahru",
    "TLK": "Tuas Link",
    "TNM": "Tanah Merah",
    "TPG": "Tanah Merah",
    "TWR": "Tuas West Road",
    "TWD": "Tuas Workshop/Depot",
    "UPD": "Ubi/Paya Lebar?",
    "WDL": "Woodlands",
    "XPO": "Expo",
    "YAO": "Yishun",
    "YCK": "Yio Chu Kang",
    "YIS": "Yishun",
    "YRB": "Yio Chu Kang",
    "YWT": "Yew Tee",
}

@st.cache_data
def load_station_mapping():
    path = Path(__file__).parent / "station_mapping.json"
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return {}

@st.cache_data
def load_page_mapping():
    path = Path(__file__).parent / "page_mapping.json"
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return {}

def get_station_full_name(code):
    return STATION_NAMES.get(code, code)

def get_line_for_station(code):
    """Best-guess line assignment for NSEWL stations"""
    nsl = ["ADM","SBW","YIS","YAO","KTB","SSO","LKO","YCK","AKO","AMK","BDI","BSD","BSH","BDL","TAP","SRO","NOV","NEW","ORC","SOM","DBG","CTH","RFP","MRB","MSP","KEM","TNM","SBO","SIM","TAM","PSR","XPO","CGO","CGA","CHD","UPD"]
    ewl = ["BNL","LKS","CNG","JUR","JPO","BBT","BGB","CCK","CKO","YWT","KDO","KRJ","MSL","WDL","CPO","YIS","YAO","KTB","SSO","LKO","YCK","AKO","AMK","BDI","BSD","BSH","BDL","TAP","SRO","NOV","NEW","ORC","SOM","DBG","CTH","RFP","MRB","MSP","SUO","CLE","CWO","DVR","BNV","COM","QUE","RDH","DLO","TIB","OTP","TPG","LVR","KAL","ALJ","PYL","EUN","KEM","BDK","TNM","SBO","SIM","TAM","PSR","XPO","CGO","CGA","CHD"]
    if code in nsl and code in ewl:
        return "NSL / EWL Interchange"
    elif code in nsl:
        return "North-South Line"
    elif code in ewl:
        return "East-West Line"
    else:
        return "Depot / Other"

def show_diagram(menu_num, label=""):
    img_path = Path(__file__).parent / "assets" / "diagrams" / f"menu{menu_num}.png"
    if img_path.exists():
        try:
            img = Image.open(img_path)
            st.image(img, caption=f"menu{menu_num}.bah — {label}", width="stretch")
            return True
        except Exception as e:
            st.error(f"Error: {e}")
            return False
    else:
        st.warning(f"menu{menu_num}.bah not found")
        return False

def main():
    st.title("⚡ SMRT NSEWL HV Power System Dashboard")
    st.markdown("*High Voltage & LV power diagram viewer for SMRT North-South & East-West Lines*")
    
    station_mapping = load_station_mapping()
    page_mapping = load_page_mapping()
    
    # Build station list with line info
    stations = []
    for code in sorted(station_mapping.keys()):
        name = get_station_full_name(code)
        line = get_line_for_station(code)
        stations.append({"code": code, "name": name, "line": line})
    
    # Sidebar
    with st.sidebar:
        st.header("Navigation")
        
        view_mode = st.radio(
            "View Mode",
            ["Station Diagrams", "Network Overview", "All 22kV Diagrams", "All 415V Diagrams", "All Layouts", "Search by Menu"],
            index=0
        )
        
        if view_mode == "Station Diagrams":
            line_filter = st.selectbox("Filter by Line", ["All", "North-South Line", "East-West Line", "NSL / EWL Interchange", "Depot / Other"])
            
            filtered = stations
            if line_filter != "All":
                filtered = [s for s in stations if s["line"] == line_filter]
            
            options = [f"{s['code']} — {s['name']}" for s in filtered]
            selected = st.selectbox("Select Station", options, index=0 if options else None)
            selected_code = selected.split(" — ")[0] if selected else None
        
        st.divider()
        st.caption(f"📊 {len(stations)} stations")
        st.caption(f"🖼️ {len(page_mapping)} diagram pages")
    
    if view_mode == "Station Diagrams" and selected_code:
        show_station(selected_code, station_mapping)
    elif view_mode == "Network Overview":
        show_overview()
    elif view_mode == "All 22kV Diagrams":
        show_all_by_type(page_mapping, "22kV")
    elif view_mode == "All 415V Diagrams":
        show_all_by_type(page_mapping, "415V")
    elif view_mode == "All Layouts":
        show_all_by_type(page_mapping, "Layout")
    elif view_mode == "Search by Menu":
        show_search()

def show_station(code, mapping):
    full_name = get_station_full_name(code)
    line = get_line_for_station(code)
    
    st.header(f"{code} — {full_name}")
    st.caption(f"Line: {line}")
    
    pages = mapping.get(code, [])
    if not pages:
        st.warning("No diagrams mapped for this station yet.")
        return
    
    # Group by type
    by_type = {}
    for p in pages:
        t = p['type']
        if t not in by_type:
            by_type[t] = []
        by_type[t].append(p)
    
    # Sort types: 22kV first, then 415V, then Layouts
    type_order = []
    if '22kV' in by_type:
        type_order.append('22kV')
    if '415V' in by_type:
        type_order.append('415V')
    for t in sorted(by_type.keys()):
        if t.startswith('Layout') and t not in type_order:
            type_order.append(t)
    for t in sorted(by_type.keys()):
        if t not in type_order:
            type_order.append(t)
    
    tabs = st.tabs(type_order)
    for tab, t in zip(tabs, type_order):
        with tab:
            for p in by_type[t]:
                label = p.get('label', '')
                menu = p['menu']
                show_diagram(menu, label)
                st.divider()

def show_overview():
    st.header("SMRT Power Supply Network Overview")
    show_diagram(1, "Network Map")
    
    st.subheader("22kV Section Diagrams")
    cols = st.columns(3)
    section_pages = [
        (2, "TWD-MWS"), (3, "TWD-MWS / TWD-ESS / TDI"), (4, "TWD-ESS"),
        (5, "TDI / TLK"), (6, "TLK"), (7, "TWR"), (8, "TCR"), (9, "GCL"),
        (10, "JKN"), (11, "PNR"), (12, "PNR / BNL / LKS / CNG"), (13, "LKS"),
        (14, "CNG"), (15, "JUR"), (16, "JUR / SUO"), (17, "BBT"),
        (18, "BGB"), (19, "JPO"), (20, "CCK"), (21, "CCK / CKO"), (22, "CKO"),
        (23, "YWT"), (24, "KDO"), (25, "KRJ"), (26, "MSL"), (27, "WDL"),
        (28, "ADM"), (29, "SBW"), (30, "CBR"), (31, "CPO"), (32, "YIS"),
        (33, "YAO"), (34, "KTB"), (35, "SSO"), (36, "LKO"), (37, "YCK"),
        (38, "AKO"), (39, "AMK"), (40, "BDI"), (41, "BSD"), (42, "BSH"),
        (43, "BDL"), (44, "TAP"), (45, "SRO"), (46, "NOV"), (47, "NEW"),
        (48, "ORC"), (49, "SOM"), (50, "DBG"), (51, "CTH (NS)"), (52, "RFP (NS)"),
        (53, "MRB"), (54, "MSP"), (55, "SUO"), (56, "CLE"), (57, "CWO"),
        (58, "DVR"), (59, "BNV"), (60, "COM"), (61, "QUE"), (62, "RDH"),
        (63, "DLO"), (64, "TIB"), (65, "OTP"), (66, "TPG"), (67, "RFP (EW)"),
        (68, "CTH (EW)"), (69, "BGS"), (70, "LVR"), (71, "KAL"), (72, "ALJ"),
        (73, "PYL"), (74, "EUN"), (75, "KEM"), (76, "BDK"), (77, "TNM"),
        (78, "SBO"), (79, "SIM"), (80, "TAM"), (81, "PSR"), (82, "XPO"),
        (83, "CGO"), (84, "CGA"), (85, "UPD"), (86, "CHD"), (87, "SFI")
    ]
    for i, (menu, label) in enumerate(section_pages):
        with cols[i % 3]:
            if show_diagram(menu, label):
                st.caption(f"menu{menu}.bah — {label}")

def show_all_by_type(page_mapping, type_filter):
    if type_filter == "Layout":
        st.header("All Layout Diagrams")
        filtered = {int(k): v for k, v in page_mapping.items() if v['type'].startswith('Layout')}
    else:
        st.header(f"All {type_filter} Diagrams")
        filtered = {int(k): v for k, v in page_mapping.items() if v['type'] == type_filter}
    
    if not filtered:
        st.info("No diagrams found for this type.")
        return
    
    # Sort by menu number
    items = sorted(filtered.items())
    
    page_size = 6
    total_pages = (len(items) + page_size - 1) // page_size
    page = st.number_input("Page", 1, total_pages, 1) - 1
    
    start = page * page_size
    end = start + page_size
    page_items = items[start:end]
    
    for menu_num, info in page_items:
        label = info.get('label', '')
        stations = info.get('stations', [])
        st.subheader(f"menu{menu_num}.bah — {label}")
        if stations:
            st.caption(f"Stations: {', '.join(stations)}")
        show_diagram(menu_num, label)
        st.divider()
    
    st.caption(f"Showing {start+1}-{min(end, len(items))} of {len(items)}")

def show_search():
    st.header("Search by Menu Number")
    menu_num = st.text_input("Enter menu number (e.g., 12, 96, 304)", "")
    
    if menu_num and menu_num.isdigit():
        num = int(menu_num)
        page_info = page_mapping.get(str(num), {})
        
        if page_info:
            st.subheader(f"menu{num}.bah")
            st.write(f"Label: {page_info.get('label', 'N/A')}")
            st.write(f"Type: {page_info.get('type', 'N/A')}")
            st.write(f"Stations: {', '.join(page_info.get('stations', []))}")
        
        show_diagram(num)

if __name__ == "__main__":
    main()
