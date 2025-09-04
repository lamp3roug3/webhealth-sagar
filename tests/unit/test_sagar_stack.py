import aws_cdk as core
import aws_cdk.assertions as assertions

from sagar.sagar_stack import SagarStack

# example tests. To run these tests, uncomment this file along with the example
# resource in saurav/sagar_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = SagarStack(app, "sagar")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
