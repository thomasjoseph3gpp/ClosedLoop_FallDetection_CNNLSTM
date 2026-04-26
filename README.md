# ClosedLoop_FallDetection_CNNLSTM
Closed-loop fall detection and response system using cascaded CNN-LSTM models with policy-based decision-making. Achieves 99.07% binary detection accuracy and 99.07% policy decision accuracy. Patent pending. Paper under review at IEEE Sensors Journal.

# Autonomous Guardian: Closed-Loop Fall Detection and Response

**Status:** 🧪 Patent Pending (US Provisional Application No. 63/XXX,XXX, filed April 24, 2026)  
**Paper:** 📄 Under Review at IEEE Sensors Journal (Submitted April 25, 2026)

## Overview

This repository accompanies a research paper on a closed-loop autonomous fall detection and response system using cascaded CNN-LSTM models and policy-based decision-making.

## Key Results

- **Binary Fall Detection:** 99.07% accuracy, AUC 0.9991
- **17-Class Classification:** 94.65% accuracy (9 ADL + 8 fall types)
- **Policy Decision Accuracy:** 99.07% (1166/1177 test samples)
- **Inference Time:** 25-40 ms on standard CPU

## System Architecture

- **Model A:** CNN-LSTM for binary fall detection
- **Model B:** CNN-LSTM for 17-class fall type classification
- **Policy Module:** 6 sequential rules for action selection
- **Memory Module:** Tracks actions, confidence, uncertainty
- **Closed-Loop:** Iterative re-evaluation for adaptive response

## Action Space

| Action | Trigger Condition |
|--------|-------------------|
| `immediate_alert` | High confidence fall |
| `confirm_and_alert` | Stillness detected |
| `escalate_fast` | Wait count ≥ 2 or elderly high risk |
| `collect_more_data` | Uncertainty > 0.3 |
| `wait_and_monitor` | Default |
| `no_fall` | Low confidence |

## Patent & Publication

- **U.S. Provisional Patent Application:** Filed April 24, 2026
- **IEEE Sensors Journal:** Under Review (April 25, 2026)

## Author

**Thomas Joseph**  
Independent Researcher, Chandler, AZ, USA  
📧 thomasjoseph3gpp@gmail.com

## License

This repository is for informational purposes. The underlying invention is patent pending. For licensing inquiries, please contact the author.
