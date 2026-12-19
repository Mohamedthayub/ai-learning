usernames = ["alex_99", "alexander", "sara_k", "alexis_m", "john_doe"]
query = "alex"

# Case-insensitive partial match
matches = [name for name in usernames if query.lower() in name.lower()]

print(matches)
# Output: ['alex_99', 'alexander', 'alexis_m']
