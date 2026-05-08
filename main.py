from profiles import ProfileManager
from network import SocialGraph
from bfs_dfs import bfs_shortest_path, dfs_depth
from recommendations import recommend_friends


profiles = ProfileManager()
graph = SocialGraph()


profiles.add_user(1, "Aman", ["Music", "Gaming", "Coding"])
profiles.add_user(2, "Riya", ["Dance", "Music", "Travel"])
profiles.add_user(3, "Karan", ["Coding", "Gaming", "Football"])
profiles.add_user(4, "Neha", ["Reading", "Travel", "Music"])
profiles.add_user(5, "Arjun", ["Cricket", "Gaming", "Coding"])
profiles.add_user(6, "Simran", ["Dance", "Movies", "Travel"])
profiles.add_user(7, "Rahul", ["Football", "Coding", "Music"])
profiles.add_user(8, "Priya", ["Movies", "Reading", "Gaming"])


profiles.update_profile(2, interests=["Dance", "Music", "Photography"])
profiles.update_profile(5, name="Arjun Singh")


print("PROFILES")
print(profiles.get_profile(1))
print(profiles.get_profile(2))
print(profiles.get_profile(5))


for i in range(1, 9):
    graph.add_user(i)


graph.add_connection(1, 2)
graph.add_connection(1, 3)
graph.add_connection(2, 4)
graph.add_connection(3, 5)
graph.add_connection(4, 6)
graph.add_connection(5, 7)
graph.add_connection(6, 8)
graph.add_connection(2, 5)
graph.add_connection(3, 7)
graph.add_connection(1, 8)


graph.remove_connection(1, 8)


print("\nSOCIAL NETWORK")
graph.display_network()


print("\nBFS SHORTEST PATH")
print(bfs_shortest_path(graph, 1, 6))
print(bfs_shortest_path(graph, 3, 8))


print("\nDFS DEPTH 2")
print(dfs_depth(graph, 1, 2))


print("\nDFS DEPTH 3")
print(dfs_depth(graph, 1, 3))


print("\nFRIEND RECOMMENDATIONS")
recommendations = recommend_friends(1, profiles.users)

for user, score in recommendations:
    print("User:", user, "| Common Interests:", score)