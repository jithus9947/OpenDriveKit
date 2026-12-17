# WheelCal

Turn a measured straight roll into separate left and right encoder scales, then replay signed speed from a CSV or stream it through ROS 2. Try the Python example without a vehicle or ROS installation.

## First run

From this directory with Python 3.10 or later, run

    python3 -m wheelcal.cli 2 365 367 --csv demo.csv
    python3 -m unittest discover -s tests -v

The example uses a 2 m forward roll with 365 left and 367 right counts. Each wheel gets its own metres per count (0.005479452 and 0.005449591). The synthetic replay should produce approximately +1.005, +0.995, 0 and −1.005 m/s.

## Use your own data

Measure a straight roll in metres. Record each counter's increase between start and end. Replace the three positional arguments above with distance, left increase and right increase. Repeat on a separate measured route to check the error. Use consistent tyre pressure and load.

CSV columns are time_s,left,right. Use strictly increasing seconds and signed cumulative ticks, increasing forward on both wheels. Convert direction bits and unwrap counters upstream. Split recordings at resets or long gaps.

The estimator averages the two wheel displacements and divides by elapsed time. It uses the shortest trailing interval spanning at least 0.25 seconds (adjust with --window). It emits nothing during warm-up. Slip, stale counters or a failed encoder can bias results. This diagnostic tool has no motor output or fault monitor.

## ROS 2 Jazzy preview

Place this directory at ~/wheel_ws/src/wheelcal on a machine with ROS 2 Jazzy, std_msgs, rclpy and colcon. In Bash run

    source /opt/ros/jazzy/setup.bash
    cd ~/wheel_ws
    colcon build --packages-select wheelcal
    source install/setup.bash
    ros2 run wheelcal speed --ros-args -p left_scale:=0.005479452 -p right_scale:=0.005449591

Supply your own positive scales in metres/count. Publish std_msgs/msg/Int64MultiArray on /wheel_ticks with [timestamp_ns, left, right]. Use elapsed nanoseconds from one clock. Read std_msgs/msg/Float64 on /wheel_speed_mps. No messages arrive if input stops. Clock regressions reset history. Restart after a counter reset.

To test in another sourced terminal, start 'ros2 topic echo /wheel_speed_mps' and send these messages in order from a third sourced terminal.

    ros2 topic pub --once /wheel_ticks std_msgs/msg/Int64MultiArray "{data: [0, 0, 0]}"
    ros2 topic pub --once /wheel_ticks std_msgs/msg/Int64MultiArray "{data: [2000000000, 365, 367]}"

Expect approximately 1.0 m/s. Hardware and ROS integration still need validation.

## Contributing

Useful first contributions include a tested adapter for a different encoder message or a regression test for counter rollover. Open an issue describing the sensor, units, expected result and minimal anonymized sample. Include a test with each behavior change. Only share data you have permission to publish.
