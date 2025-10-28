# 下载程序

学习文档:https://www.cnblogs.com/jhno1/p/15688300.html

官方地址:https://prometheus.io/download/

```bash
# 主程序
prometheus-2.37.2.linux-amd64.tar.gz 
# 数据中转
pushgateway-1.4.3.linux-amd64.tar.gz
#以下是选择性安装
# 对接Pagerduty,是一套付费的告警软件
alertmanager-0.24.0.linux-amd64.tar.gz
node_exporter-1.4.0.linux-amd64.tar.gz

graphite_exporter-0.12.3.linux-amd64.tar.gz

# 启动node_exporter,需要放行程序默认9100端口
node_exporter-1.4.0 ./node_exporter


```

## 编辑自动启动文件

```bash
sudo vim /usr/lib/systemd/system/node_exporter.service
#添加以下配置
[Unit]
Description=node_export
Documentation=https://github.com/prometheus/node_exporter
After=network.target

[Service]
Type=simple
User=thell
ExecStart= /opt/module/node_exporter-1.4.0/node_exporter
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

设置开机启动

```bash
systemctl enable node_exporter.service
#启动
systemctl start node_exporter.service
#查看启动状态
systemctl status node_exporter.service
```

启动prometheus

```bash
# nohup后台启动 指定配置文件 指定日志文件 后台输入 &后台运行
prometheus-2.37.2 nohup ./prometheus --config.file=prometheus.yml > ./prometheus.log 2>&1 &
```



# 安装

安装主程序

```bash
# 安装
tar -zxvf prometheus-2.37.2.linux-amd64.tar.gz -C ./module
# 更改名称
module mv prometheus-2.37.2.linux-amd64 prometheus-2.37.2
# 进入主程序目录
cd module/prometheus-2.37.2
➜  prometheus-2.37.2 ls
console_libraries  consoles  LICENSE  NOTICE  prometheus  prometheus.yml  promtool
# 配置prometheus
vim prometheus.yml
#添加配置
# The job name is added as a label `job=<job_name>` to any timeseries scraped from this config.
  - job_name: "prometheus"

    # metrics_path defaults to '/metrics'
    # scheme defaults to 'http'.

    static_configs:
      - targets: ["localhost:9090"]
  # 添加PushGateway 监控配置
  - job_name: "pushgateway"
    static_configs:
    - targets: ["localhost:9091"]
      labels:
        instance: pushgateway
  # 添加Node Exporter 监控配置
  - job_name: "node exporter"
    static_configs:
    - targets: ["localhost:9100"] #有多个可以添加多个配置主机
```

