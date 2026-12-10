# ERPNext v16 简体中文翻译

## 可安装汉化应用

本版提供 1,515 条简体中文翻译。已在 Frappe 16.63.1、ERPNext 16.62.0 测试站走通物料建档、工单、工序卡和成品入库，并在浏览器复核 25 处字段及页签修订。

[下载 v0.1.2](https://github.com/jerryhe16/erpnext-v16-zh-cn-ui/releases/tag/v0.1.2) · [安装、回退和维护说明](APP.md) · [词条来源](词条来源.csv)

在 Bench 目录执行，将 TEST_SITE 换成测试站名：

```sh
bench get-app --branch v0.1.2 erpnext_zh_hans https://github.com/jerryhe16/erpnext-v16-zh-cn-ui.git
bench --site TEST_SITE install-app erpnext_zh_hans
bench --site TEST_SITE clear-cache
```

汉化应用适用 [GPL-3.0](LICENSE-app)，上游署名见 [NOTICE.md](NOTICE.md)。

## 可选的站点级补译

原有的 19 条站点级译文位于 [translations.csv](translations.csv)。运行以下命令先预览，再按需写入测试站。已有自定义译文优先。安装工具采用 [MIT](LICENSE)。

```sh
./env/bin/python /path/to/erpnext-v16-zh-cn-ui/install.py --site TEST_SITE
./env/bin/python /path/to/erpnext-v16-zh-cn-ui/install.py --site TEST_SITE --apply
```

应用前先备份。工具会在站点的 private/backups 记录本次新增的键，文件名以 zh-ui-before.json 结尾。回退时按记录核对并移除对应的新增译文，然后清理站点缓存。
