#!/usr/bin/env bash
# Dual 5090 HOST, read-only (12-22 00:3x, Opus; user 00:24 "根据我们的失败log，查找资料；看看如何设置，能让这台机器稳定运行").
# What the public reports on RTX 5090 drops under Linux ask about first: driver / kernel / board / BIOS, the PCIe link and
# its error counters, ASPM, the Xid codes and NVRM errors in our saved drop logs (~/gpu_drop_5090_*/), power and
# temperature just before each drop. Changes nothing. Prints a report and keeps it in ~/gpu_diag_5090_<time>.txt.
#   bash -c "$(docker exec mwam5090 cat /workspace/FastWAM-memory2/scripts/fullft/gpu_diag_5090.sh)"
OUT=$HOME/gpu_diag_5090_$(date +%Y%m%d_%H%M).txt
{
echo "== host $(hostname) $(date '+%F %T')"
echo "-- kernel: $(uname -r)"
echo "-- kernel command line: $(cat /proc/cmdline)"
echo "-- ASPM policy: $(cat /sys/module/pcie_aspm/parameters/policy 2>/dev/null || echo n/a)"
echo "-- driver: $(head -n 1 /proc/driver/nvidia/version 2>/dev/null)"
echo "-- module license (Dual MIT/GPL = open kernel module): $(modinfo -F license nvidia 2>/dev/null) version $(modinfo -F version nvidia 2>/dev/null)"
echo "-- nvidia module options: $(cat /etc/modprobe.d/*.conf 2>/dev/null | grep -i '^options nvidia' | tr '\n' ';')"
echo "-- board / BIOS / CPU:"
for k in baseboard-manufacturer baseboard-product-name bios-version bios-release-date system-product-name; do
  printf '   %-24s %s\n' "$k" "$(dmidecode -s $k 2>/dev/null)"; done
echo "   cpu                      $(lscpu 2>/dev/null | sed -n 's/^Model name: *//p')"
echo "-- GPUs (vbios, link, power, clocks):"
nvidia-smi --query-gpu=index,pci.bus_id,vbios_version,pcie.link.gen.max,pcie.link.gen.current,pcie.link.width.max,pcie.link.width.current,power.limit,power.max_limit,clocks.max.sm,clocks.max.mem,temperature.gpu,persistence_mode --format=csv 2>&1 | sed 's/^/   /'
echo "-- GSP firmware: $(nvidia-smi -q 2>/dev/null | grep -i 'GSP Firmware Version' | tr -s ' ' | tr '\n' ';')"
echo "-- PCIe path and link of each GPU (GPU and its upstream ports): capability / status / AER counters"
for g in $(lspci -D -d 10de: 2>/dev/null | awk '/VGA|3D/ {print $1}'); do
  p=$(readlink -f /sys/bus/pci/devices/$g)
  echo "   GPU $g path: $(echo $p | grep -o '[0-9a-f]\{4\}:[0-9a-f]\{2\}:[0-9a-f]\{2\}\.[0-9]' | tr '\n' ' ')"
  for d in $(echo $p | grep -o '[0-9a-f]\{4\}:[0-9a-f]\{2\}:[0-9a-f]\{2\}\.[0-9]' | tail -n 3); do
    echo "     $d $(lspci -s $d 2>/dev/null | cut -c9-80)"
    lspci -vvv -s $d 2>/dev/null | grep -E 'LnkCap:|LnkSta:|LnkCtl:' | sed 's/^\s*/       /' | cut -c1-150
    for a in aer_dev_correctable aer_dev_nonfatal aer_dev_fatal; do
      f=/sys/bus/pci/devices/$d/$a
      [ -f $f ] && echo "       $a: $(awk '$2 != 0' $f | tr '\n' ' ' | cut -c1-200)"
    done
    echo "       runtime PM: $(cat /sys/bus/pci/devices/$d/power/control 2>/dev/null) / $(cat /sys/bus/pci/devices/$d/power/runtime_status 2>/dev/null)"
  done
done
echo "-- every saved drop (~/gpu_drop_5090_*): Xid codes, first NVRM error, fallen-off / GSP / AER lines"
for D in $(ls -d $HOME/gpu_drop_5090_* 2>/dev/null); do
  echo "   == $(basename $D)"
  for f in $D/kernel_previous_boot.txt $D/kernel_this_boot.txt $D/dmesg_T.txt; do
    [ -f $f ] || continue
    x=$(grep -ho 'Xid ([^)]*): [0-9]*' $f | sed 's/Xid (PCI:\([^)]*\)): /\1 Xid /' | sort | uniq -c | tr -s ' ' | tr '\n' ';')
    first=$(grep -m 1 'NVRM: GPU[0-9]* \|NVRM: Xid' $f | cut -c1-170)
    n_off=$(grep -c 'fallen off the bus' $f); n_gsp=$(grep -ci 'GSP.*timeout\|heartbeat\|_kgspLogRpcSanityCheckFailure' $f)
    n_aer=$(grep -ci 'AER\|PCIe Bus Error' $f); n_tlb=$(grep -c 'TLB invalidation failed' $f)
    echo "   $(basename $f): Xid [$x] fallen-off $n_off, GSP $n_gsp, AER $n_aer, TLB-invalidation $n_tlb"
    [ -n "$first" ] && echo "     first: $first"
    grep -m 3 -i 'AER\|PCIe Bus Error' $f | cut -c1-170 | sed 's/^/     aer: /'
    grep -m 2 'Xid' $f | cut -c1-170 | sed 's/^/     xid: /'
  done
done
echo "-- power log: last readings before each card froze (a dropped card repeats its last values)"
for W in $(ls $HOME/gpu_watch_5090*.csv 2>/dev/null); do
  awk -F', ' -v w=$(basename $W) '
    { k = $2; if ($3 == last[k] && $4 == lt[k]) { rep[k]++ } else { if (rep[k] >= 6) printf "   %s GPU%s frozen at %s since %s (%d repeats)\n", w, k, last[k], since[k], rep[k]; rep[k] = 0; since[k] = $1 }
      last[k] = $3; lt[k] = $4 }
    END { for (k in rep) if (rep[k] >= 6) printf "   %s GPU%s frozen at %s since %s (%d repeats, to the end)\n", w, k, last[k], since[k], rep[k] }' $W
done
echo "-- power supply: not readable from software (model and wattage, and whether each card has its own 12V-2x6 cable, are the user's to tell)"
} 2>&1 | tee $OUT
echo "report kept in $OUT"
