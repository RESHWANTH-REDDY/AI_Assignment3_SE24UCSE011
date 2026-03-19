import heapq

graph = {
    "Hyderabad": {"Bangalore": 570, "Chennai": 630, "Mumbai": 710},
    "Bangalore": {"Hyderabad": 570, "Chennai": 350},
    "Chennai": {"Hyderabad": 630, "Bangalore": 350, "Kolkata": 1670},
    "Mumbai": {"Hyderabad": 710, "Delhi": 1400},
    "Delhi": {"Mumbai": 1400, "Kolkata": 1500},
    "Kolkata": {"Delhi": 1500, "Chennai": 1670}
}

def dijkstra(graph, start):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances

if __name__ == "__main__":
    start = input("Enter start city: ")
    result = dijkstra(graph, start)

    print("\nShortest distances:")
    for city, dist in result.items():
        print(city, ":", dist)
