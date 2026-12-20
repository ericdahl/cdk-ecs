from aws_cdk import Stack
from aws_cdk import aws_ecs as ecs
from aws_cdk import aws_ecs_patterns as ecs_patterns
from aws_cdk import aws_applicationautoscaling as appscaling
from constructs import Construct


class EcsServiceEc2Nginx(Stack):

    def __init__(self, scope: Construct, construct_id: str, cluster, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        service = ecs_patterns.ApplicationLoadBalancedEc2Service(self, "nginx",
                                                                 cluster=cluster,
                                                                 memory_limit_mib=1024,
                                                                 cpu=512,
                                                                 task_image_options=ecs_patterns.ApplicationLoadBalancedTaskImageOptions(
                                                                     image=ecs.ContainerImage.from_registry(
                                                                         "nginx:stable"),
                                                                 )
                                                                 )

        target = service.service.auto_scale_task_count(min_capacity=1,
                                                       max_capacity=10)

        target.scale_on_request_count("ReqCountScalePolicy",
                                      requests_per_target=50,
                                      target_group=service.target_group)

        target.scale_on_schedule("TestSchedulePolicy",
                                 schedule=appscaling.Schedule.cron(hour="8", minute="0"),
                                 min_capacity=3
                                 )
