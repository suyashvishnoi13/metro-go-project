# ================== METRO DATA ==================

LINES = {
    "Red": [
        "Rithala", "Rohini West", "Rohini East", "Pitampura", "Kohat Enclave",
        "Netaji Subhash Place", "Keshav Puram", "Kanhaiya Nagar", "Inderlok",
        "Shastri Nagar", "Pratap Nagar", "Pul Bangash", "Tis Hazari",
        "Kashmere Gate", "Shastri Park", "Seelampur", "Welcome", "Shahdara",
        "Mansarovar Park", "Jhilmil", "Dilshad Garden", "Shaheed Nagar",
        "Raj Bagh", "Major Mohit Sharma", "Shyam Park", "Mohan Nagar",
        "Arthala", "Hindon River", "Shaheed Sthal"
    ],

    "Yellow": [
        "Samaypur Badli", "Rohini Sector 18", "Haiderpur Badli Mor",
        "Jahangirpuri", "Adarsh Nagar", "Azadpur", "Model Town", "GTB Nagar",
        "Vishwavidyalaya", "Vidhan Sabha", "Civil Lines", "Kashmere Gate",
        "Chandni Chowk", "Chawri Bazar", "New Delhi", "Rajiv Chowk",
        "Patel Chowk", "Central Secretariat", "Udyog Bhawan",
        "Lok Kalyan Marg", "Jor Bagh", "INA", "AIIMS", "Green Park",
        "Hauz Khas", "Malviya Nagar", "Saket", "Qutub Minar", "Chhatarpur",
        "Sultanpur", "Ghitorni", "Arjan Garh", "Guru Dronacharya",
        "Sikandarpur", "MG Road", "IFFCO Chowk", "Huda City Centre"
    ],

    "Blue": [
        "Dwarka Sector 21", "Dwarka Sector 8", "Dwarka Sector 9",
        "Dwarka Sector 10", "Dwarka Sector 11", "Dwarka Sector 12",
        "Dwarka Sector 13", "Dwarka Sector 14", "Dwarka", "Dwarka Mor",
        "Nawada", "Uttam Nagar West", "Uttam Nagar East", "Janakpuri West",
        "Janakpuri East", "Tilak Nagar", "Subhash Nagar", "Tagore Garden",
        "Rajouri Garden", "Ramesh Nagar", "Moti Nagar", "Kirti Nagar",
        "Shadipur", "Patel Nagar", "Rajendra Place", "Karol Bagh",
        "Jhandewalan", "RK Ashram Marg", "Rajiv Chowk",
        "Barakhamba Road", "Mandi House", "Pragati Maidan",
        "Indraprastha", "Yamuna Bank", "Akshardham",
        "Mayur Vihar Phase 1", "Mayur Vihar Extension", "New Ashok Nagar",
        "Noida Sector 15", "Noida Sector 16", "Noida Sector 18",
        "Botanical Garden", "Golf Course", "Noida City Centre"
    ]
}

# ================== STATION → LINES ==================

def build_station_lines(lines):
    station_lines = {}
    for line, stations in lines.items():
        for station in stations:
            station_lines.setdefault(station, []).append(line)
    return station_lines


STATION_LINES = build_station_lines(LINES)

# ================== GRAPH BUILD ==================

def build_graph_from_lines(lines, default_weight=2):
    graph = {}
    for stations in lines.values():
        for i in range(len(stations) - 1):
            u, v = stations[i], stations[i + 1]
            graph.setdefault(u, {})[v] = default_weight
            graph.setdefault(v, {})[u] = default_weight
    return graph


GRAPH = build_graph_from_lines(LINES)

# ================== LINE COLORS ==================

LINE_COLORS = {
    "Red": "#d32f2f",
    "Yellow": "#ffd400",
    "Blue": "#0052cc",
    "Green": "#2e7d32",
    "Violet": "#7b1fa2",
    "Pink": "#ec407a",
    "Magenta": "#c2185b",
    "Orange": "#ef6c00",
    "Grey": "#616161"
}

# ================== DIJKSTRA ==================

import heapq

INTERCHANGE_PENALTY = 5


def dijkstra(graph, start, end):
    pq = [(0, start, None, [start])]
    dist = {node: float("inf") for node in graph}
    dist[start] = 0

    while pq:
        cost, node, prev_line, path = heapq.heappop(pq)

        if node == end:
            return path, cost

        if cost > dist[node]:
            continue

        for neigh, weight in graph[node].items():
            for line in STATION_LINES[neigh]:
                penalty = 0
                if prev_line and prev_line != line:
                    penalty = INTERCHANGE_PENALTY

                new_cost = cost + weight + penalty
                if new_cost < dist[neigh]:
                    dist[neigh] = new_cost
                    heapq.heappush(pq, (new_cost, neigh, line, path + [neigh]))

    return [], float("inf")
