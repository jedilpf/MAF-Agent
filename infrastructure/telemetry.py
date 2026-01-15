import logging
import sys
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter

def configure_telemetry(service_name: str = "maf_agent_workflow"):
    """
    [Enterprise] 配置 OpenTelemetry 追踪和日志。
    用于生产环境的可观测性，追踪 Agent 的思考路径。
    """
    # 1. 设置 TracerProvider
    provider = TracerProvider()
    
    # 2. 输出到控制台 (实际企业场景可改为 Jaeger/Zipkin/AzureMonitor)
    processor = BatchSpanProcessor(ConsoleSpanExporter())
    provider.add_span_processor(processor)
    
    # 3. 注册全局 Tracer
    trace.set_tracer_provider(provider)
    
    # 4. 配置 Python 标准日志
    logging.basicConfig(
        stream=sys.stdout,
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(service_name)
    logger.info(f"OpenTelemetry configured for service: {service_name}")
    
    return trace.get_tracer(service_name), logger

# 全局单例
tracer, logger = configure_telemetry()
