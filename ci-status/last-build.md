run: 52208554169
result: failure
time: 2026-12-28T02:19:30Z

```
+ set -e
+ echo '=== submodules ==='
=== submodules ===
+ read -r name url sha
+ rm -rf modules/miuix
+ git clone -q https://github.com/HapeLee/miuix.git modules/miuix
+ git -C modules/miuix checkout -q 3c31e236eb9205d10c5c71ef3cfc69abd84ba075
+ read -r name url sha
+ rm -rf modules/coui
+ git clone -q https://github.com/HapeLee/COUI-Kit.git modules/coui
+ git -C modules/coui checkout -q 25b4e6cc326a69237bca4d562cf0eb0ad762785a
+ read -r name url sha
+ rm -rf modules/mochi
+ git clone -q https://github.com/HapeLee/mochi-compose.git modules/mochi
+ git -C modules/mochi checkout -q 6e76e36ebac607ec692a37eccc9a2e8a9bf0335e
+ read -r name url sha
+ ls modules/miuix
+ head
AGENTS.md
CLAUDE.md
LICENSE
README.md
assets
baselineprofile
build-logic
build.gradle.kts
docs
example
+ echo '=== android sdk ==='
=== android sdk ===
+ export ANDROID_HOME=/usr/local/lib/android/sdk
+ ANDROID_HOME=/usr/local/lib/android/sdk
+ export ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
+ ANDROID_SDK_ROOT=/usr/local/lib/android/sdk
+ echo 'sdk: /usr/local/lib/android/sdk'
sdk: /usr/local/lib/android/sdk
+ ls /usr/local/lib/android/sdk
+ head
build-tools
cmake
cmdline-tools
extras
licenses
ndk
packages-list.txt
platform-tools
platforms
+ yes
+ /usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager --licenses
yes: standard output: Broken pipe
+ /usr/local/lib/android/sdk/cmdline-tools/latest/bin/sdkmanager --install platform-tools 'platforms;android-36' 'platforms;android-37.0' 'platforms;android-37.1' 'build-tools;36.0.0' 'build-tools;37.0.0'
Loading package information...                                                  Loading local repository...                                                     [                                       ] 3% Loading local repository...        [                                       ] 3% Fetch remote repository...         [=                                      ] 3% Fetch remote repository...         [=                                      ] 4% Fetch remote repository...         [=                                      ] 5% Fetch remote repository...         [==                                     ] 5% Fetch remote repository...         [==                                     ] 6% Fetch remote repository...         [==                                     ] 7% Fetch remote repository...         [==                                     ] 7% Computing updates...               [===                                    ] 8% Computing updates...               [===                                    ] 10% Computing updates...              [=======================================] 100% Computing updates...             

+ echo '=== ui forks ==='
=== ui forks ===
+ python3 scripts/prepare-ui-forks.py
Traceback (most recent call last):
  File "/home/runner/work/shiyue/shiyue/scripts/prepare-ui-forks.py", line 187, in <module>
    prepare(arguments.check, arguments.java_home, arguments.gradle_user_home)
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/shiyue/shiyue/scripts/prepare-ui-forks.py", line 143, in prepare
    commit = validate_fork(name, versions, strict_suffix=True)
  File "/home/runner/work/shiyue/shiyue/scripts/prepare-ui-forks.py", line 112, in validate_fork
    raise RuntimeError(f"modules/{name} 与记录的子模块提交不一致，请确认后更新子模块指针")
RuntimeError: modules/coui 与记录的子模块提交不一致，请确认后更新子模块指针
```
