# SPDX-License-Identifier: Apache-2.0

import importlib
import importlib.resources
import pkgutil
import unittest

import grpc

import fabric_protos
from fabric_protos.gateway import gateway_pb2, gateway_pb2_grpc


class GeneratedBindingsTest(unittest.TestCase):
    def test_all_generated_modules_are_importable(self):
        module_names = sorted(
            module.name
            for module in pkgutil.walk_packages(
                fabric_protos.__path__,
                prefix=f"{fabric_protos.__name__}.",
            )
        )

        self.assertTrue(module_names)
        for module_name in module_names:
            with self.subTest(module=module_name):
                importlib.import_module(module_name)

    def test_package_includes_typing_marker(self):
        self.assertTrue(
            importlib.resources.files("fabric_protos").joinpath("py.typed").is_file()
        )

    def test_gateway_message_and_stub_are_usable(self):
        request = gateway_pb2.EvaluateRequest(channel_id="test-channel")
        channel = grpc.insecure_channel("localhost:1")

        self.addCleanup(channel.close)
        self.assertEqual(request.channel_id, "test-channel")
        self.assertIsInstance(
            gateway_pb2_grpc.GatewayStub(channel),
            gateway_pb2_grpc.GatewayStub,
        )


if __name__ == "__main__":
    unittest.main()
