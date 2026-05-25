Links: 
-https://docs.sqlalchemy.org/en/20/core/engines.html#sqlalchemy.create_engine

```shell
taskiq worker core.taskiq_broker:broker --fs-discover --tasks-pattern "**/tasks"
taskiq worker core.taskiq_broker:broker --worker 1 --fs-discover --tasks-pattern "**/tasks"
taskiq worker core.taskiq_broker:broker --worker 1 --no-configure-logging --fs-discover --tasks-pattern "**/tasks"

faststream run fs_subs.app:app
faststream docs serve fs_subs.app:app --port 80
``` 