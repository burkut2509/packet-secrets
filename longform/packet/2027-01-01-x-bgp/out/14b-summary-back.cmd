ispa|vtysh -c "show bgp summary" | awk '/^Neighbor|^192/{print $1,$3,$9,$10,$11}' | column -t
