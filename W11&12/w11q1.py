server_config = {"timeout": 300, "status": "active"}

print("Status:", server_config["status"])

print("Admin Email:", server_config.get("admin_email", "Not Set"))

print("Total Settings:", len(server_config))

print("Keys:", list(server_config.keys()))
print("Values:", list(server_config.values()))

server_config["timeout"] = -server_config["timeout"]

server_config["max_connections"] = 100

print("After Modification:", server_config)

server_config.pop("timeout", None)

print("After Removing timeout:", server_config)


sorted_keys = sorted(server_config.keys())

print("Sorted Keys:", sorted_keys)
