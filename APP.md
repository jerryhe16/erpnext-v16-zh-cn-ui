# ERPNext 简体中文补译

适配基线为 Frappe 16.63.1、ERPNext 16.62.0，语言代码为 zh。该应用只提供 Frappe 原生翻译资源。源码、术语表和校验工具可随仓库共同维护。站点自己的 Translation 记录在应用词库之后生效。

## 试装和回退

先在与正式环境同版本的测试站验证。解压后进入包含 pyproject.toml 的源码目录，运行：

    python3 tools/validate.py

若从源码压缩包安装，先在解压的独立目录中创建本地 Git 仓库，让 Bench 能克隆应用。通过 Git 克隆得到的源码可以直接使用其仓库地址。

    git init
    git add .
    git commit -m "Import ERPNext Simplified Chinese catalog"

在 bench 目录执行下列命令，将路径和测试站名替换为实际值。应用目录名使用 erpnext_zh_hans。

    bench get-app erpnext_zh_hans file:///absolute/path/to/erpnext_zh_hans
    bench --site TEST_SITE install-app erpnext_zh_hans
    bench --site TEST_SITE clear-cache
    bench --site TEST_SITE list-apps

将测试用户语言设为简体中文，刷新浏览器。在生产模块查看“与上一修订版比较”“按工序产出物料”，在库存模块检查估值单价和库存台账，在 Flow 设置查看“审批模式”。卸载前备份测试站，再运行：

    bench --site TEST_SITE backup
    bench --site TEST_SITE uninstall-app erpnext_zh_hans
    bench --site TEST_SITE clear-cache

## 如何贡献译文

编辑 erpnext_zh_hans/translations/zh.csv，每行是英文、简体中文、上下文，无表头。优先沿用官方译文，结合实际表单确认动作、对象和状态。英文和上下文共同标识一条译文。保留占位符、代码标识及标签。更新之前先验证站点是否仍缺译，上游已修复的条目应从覆盖包撤下。术语选择见《术语.tsv》。

校验命令会检查重复键、空译文和格式标记。自动校验无法判断翻译的业务含义，需要结合界面抽查。安装包未包含站点内部维护清单。

## 在 GitHub 维护

以本应用目录作为独立仓库的根目录。业务人员发现问题时，用“漏译或术语不一致”模板建 Issue，填写版本、页面、实际显示和建议译文。维护者按模块开分支，修改词库，并在“词条来源.csv”中登记来源。若要调整多个页面共用的词，请同步更新“术语.tsv”。

每个 PR 说明影响的页面、旧译和新译，关联对应 Issue。仓库内的 GitHub Actions 会检查词库并构建 wheel。涉及单据状态、库存移动或生产动作的修改，由熟悉该业务的同事在测试站点开对应单据复核。通过后合并，更新应用版本，打版本标签并创建 Release，注明验收过的 ERPNext/Frappe 版本与工作流程。升级上游后重新核对自有词条，移除已被上游正确覆盖的译文。
