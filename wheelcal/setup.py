from setuptools import setup

setup(name="wheelcal", version="0.1.0", packages=["wheelcal"],
      data_files=[("share/ament_index/resource_index/packages", ["resource/wheelcal"]),
                  ("share/wheelcal", ["package.xml"])],
      entry_points={"console_scripts": ["calibrate=wheelcal.cli:main", "speed=wheelcal.node:main"]})
