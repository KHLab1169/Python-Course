SECONDS_PER_DAY = 24 * 60 * 60   # written out so the reader sees where 86400 comes from

uptime_seconds = 1_000_000
days = uptime_seconds // SECONDS_PER_DAY
hours = uptime_seconds % SECONDS_PER_DAY // 3600

# Show whole days and hours only: users do not care about the seconds here
print("Up for", days, "days and", hours, "hours")