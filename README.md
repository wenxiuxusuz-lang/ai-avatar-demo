# AI 分身 Demo

一个用于样机验证的 Streamlit 项目。

当前版本支持：

- 输入名字
- 回答 5 道性格题
- 生成人格描述
- 进入聊天页
- 使用模拟回复完成多轮对话

## 本地运行

如果你的电脑里 `python` 和 `pip` 命令可用：

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

如果你的电脑里这两个命令不可用，就用你本机已经安装好的 Python 路径来运行。

## 项目说明

- `app.py`：主应用
- `requirements.txt`：依赖
- `.streamlit/config.toml`：页面主题配置
- `.streamlit/secrets.toml`：后续接真实 API 时再填写，不上传
