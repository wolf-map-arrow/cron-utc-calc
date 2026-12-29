import datetime, sys, tomllib
cfg = tomllib.load(open(sys.argv[1], "rb"))
now = datetime.datetime.now(datetime.timezone.utc).replace(second=0, microsecond=0)
step = int(cfg.get("every_minutes", 5))
delta = step - (now.minute % step)
nxt = now + datetime.timedelta(minutes=delta)
print(f"job={cfg.get('name', 'default')}")
print(f"next_utc={nxt.strftime('%Y-%m-%dT%H:%M:%SZ')}")