# OpenDriveKit

Small tools for robotics teams working with wheeled vehicles. The first module, [WheelCal](wheelcal/README.md), estimates metres per encoder count for each wheel and replays signed speed from timestamped counts.

## Try it without hardware

Run these commands from the repository root with Python 3.10 or later.

    cd wheelcal
    python3 -m wheelcal.cli 2 365 367 --csv demo.csv
    python3 -m unittest discover -s tests -v

The example moves forward, stops and reverses. The last speed is approximately −1.005 m/s. The example uses synthetic timestamps and tick data.

## ROS 2 Jazzy

Follow the [module instructions](wheelcal/README.md) to build the optional node. Live ROS and hardware verification are pending. The node only reports measurements.

## Contributing

To report a discrepancy, include the measured distance, expected speed, counter convention and a small anonymized recording. Pull requests should include a reproducible test. See the [MIT license](LICENSE).
