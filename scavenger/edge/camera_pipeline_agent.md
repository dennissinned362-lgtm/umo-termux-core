# Camera Pipeline Agent — ScavengerCamPrimary

Parent: Master Orchestrator. Offline camera+flash to morph flags for scoring.fuse().
Stages: stabilize, flash stack, specular map, texture heuristics, operator confirm, log.
Conservative: uncertain texture → fewer positive flags. No high-power laser.
Implementation order: manual CLI (done) → capture script → OpenCV heuristics → optional TFLite → AR shell.
