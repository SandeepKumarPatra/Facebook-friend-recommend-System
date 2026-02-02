# Facebook-friend-recommend-System
implementation of a Friend Recommendation System using a Graph data structure (specifically an Adjacency List)

This is a neat implementation of a Friend Recommendation System using a Graph data structure (specifically an Adjacency List). It uses the "Friend of a Friend" logic—the same fundamental concept used by social media giants to suggest new connections.

🚀 Overview
This project simulates a social network using an Adjacency List. It allows users to build a network of "Friends" (Edges) and "Users" (Vertices) and uses a simple traversal algorithm to recommend new friends.

🛠️ Features
Graph Construction: Dynamically add users and bidirectional friendships.

Friend of a Friend (Foaf) Logic: Recommends users who are connected to your direct friends but are not currently your friends.

Bidirectional Edges: Automatically ensures that if Sandeep is friends with Gagan, Gagan is also friends with Sandeep.

📋 How It Works
The recommendation engine follows these steps:

Identify the target user (e.g., "Sandeep").

Look at Sandeep's friends (e.g., "Gagan").

Look at "Gagan's" friends (e.g., "Lulu").

If "Lulu" is not "Sandeep," suggest "Lulu" as a potential friend.
