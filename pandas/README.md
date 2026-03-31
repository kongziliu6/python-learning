# Pandas 功能学习

本目录已拆分为两部分：

- `basic/`：Pandas 基础学习（但内容贴近量化实战常用操作）
- `quant/`：量化数据开发实战案例

## 一、Pandas 基础学习（basic）

建议顺序：

1. `basic/01_series_dataframe.py`：Series/DataFrame 创建与基础查看
2. `basic/02_selection_filter.py`：列选择、条件筛选、排序
3. `basic/03_groupby_merge.py`：分组聚合与表连接
4. `basic/04_time_series.py`：时间序列、收益率、滚动、重采样
5. `basic/05_missing_and_reshape.py`：缺失值与长宽表转换
6. `basic/06_groupby_transform_shift.py`：`shift`/`pct_change`/`transform`/分组滚动
7. `basic/07_datetime_index_reindex.py`：时间索引、`reindex` 补齐日历、日期切片
8. `basic/08_merge_asof_intro.py`：`merge_asof` 时间对齐（量化高频）
9. `basic/09_performance_tips.py`：性能优化入门（向量化、`apply`对比、内存优化）
10. `basic/exercises_basic.py`：基础练习（含量化常用操作）

这部分重点补全了量化实战中高频会用到的 Pandas 技法：

- `groupby + shift/pct_change/rolling/transform`
- 时间索引与交易日历对齐（`DatetimeIndex` + `reindex`）
- 时间点匹配（`merge_asof`）
- 缺失值处理与宽长表转换（`pivot`/`melt`）
- 性能与资源优化（向量化、`category`、`downcast`）

## 二、量化实战（quant）

建议顺序：

1. `quant/01_quant_factor_pipeline.py`：因子与标签基础流水线
2. `quant/02_quant_data_engineering.py`：读取/清洗/校验/导出
3. `quant/03_intraday_to_daily_pipeline.py`：分钟线聚合日线（OHLC/VWAP）
4. `quant/04_multisource_alignment.py`：多源对齐与防未来函数
5. `quant/05_factor_evaluation_basics.py`：IC、分层收益、换手率
6. `quant/06_exercises_pandas.py`：量化练习题

## 运行方式

在项目根目录执行（示例）：

```bash
python pandas\basic\01_series_dataframe.py
python pandas\basic\08_merge_asof_intro.py
python pandas\basic\09_performance_tips.py
python pandas\quant\02_quant_data_engineering.py
python pandas\quant\05_factor_evaluation_basics.py
```
