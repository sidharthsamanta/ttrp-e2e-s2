I compare original and calibrated probabilities on the temporal validation window. The January list contains the forty highest probabilities with customer ID as the tie-breaker. Their sum is the expected number of buyers.

The ten-band report is produced by src/calibrate.py before the selection is persisted, regardless of whether calibrated or original probabilities win. src/train.py also preserves the separate five-band report from the previous decision-tree exercise. The call-list test demonstrates customer ID ordering when probabilities tie.
