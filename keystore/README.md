# 拾阅 公开自用签名

这个仓库的 release/debug 包都用档案里的自用 RSA 2048 签名（并非生产密钥，也不用于任何上架分发）。

| 项 | 值 |
| --- | --- |
| 密钥文件 | `shiyue-release.jks`（JKS，base64 存在 `shiyue-release.jks.b64`） |
| store / key 口令 | `shiyue123` |
| alias | `shiyue` |
| DN | `CN=ShiYue, OU=Personal, O=ShiYue, L=Lianyungang, ST=Jiangsu, C=CN` |
| 有效期 | 10950 天（2026-12 至 2056-12） |

CI 里 `base64 -d` 还原后通过 `-PRELEASE_STORE_FILE/-PRELEASE_STORE_PASSWORD/-PRELEASE_KEY_ALIAS/-PRELEASE_KEY_PASSWORD` 传进 `app/build.gradle.kts`。

本地出包同理：

```bash
base64 -d keystore/shiyue-release.jks.b64 > keystore/shiyue-release.jks
./gradlew assembleAppCoreRelease -PenableAbiSplits=true \
  -PRELEASE_STORE_FILE=../keystore/shiyue-release.jks \
  -PRELEASE_STORE_PASSWORD=shiyue123 \
  -PRELEASE_KEY_ALIAS=shiyue \
  -PRELEASE_KEY_PASSWORD=shiyue123
```

注意：以前 CI 出的 debug 包用的是 runner 临时 debug 签名，与本签名不同；换装新版前需先卸载旧包。
