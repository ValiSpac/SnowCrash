__
```
level02@SnowCrash:~$ ls -a
.  ..  .bash_logout  .bashrc  level02.pcap  .profile
```
Found packet capture file;
__
```
┌──(kali㉿kali)-[~/42/SnowCrash/level02]
└─$ scp -P 4242 level02@192.168.118.148:/home/user/level02/level02.pcap .
```
We follow the TCP stream and decode it and we see that we have the `.`. Going to that packet we can see that the last byte is f7 wich translated from hex into 127 ASCII will represent the del key.
 The password will become `ft_waNDReL0L`