# Hyperledger Fabric gRPC Service Definitions

This repository contains the [grpc] service and [protocol buffer][protobuf] definitions for the Hyperledger Fabric project.
Tools like `protoc` can transform these definitions into code that can be used by clients and libraries to interact with Fabric.

Language bindings for Go, Node, Java and Python are generated from the protocol buffer definitions within this repository, and published for use by other projects. For more information, please see the [documentation](https://hyperledger.github.io/fabric-protos/).

Issues and pull requests related to any of the published language bindings should be raised in this repository.

## Building and testing

### Build using make

The following Makefile targets are available:

- `make lint` - run [Buf] linter and breaking change detection
- `make javabindings` - run Java bindings code generation
- `make nodebindings` - run Node.js bindings code generation
- `make pythonbindings` - run Python bindings code generation

The Python bindings are currently generated using `grpc_tools.protoc` and a post-processing step for package import normalization. They do not currently use `buf generate` directly.

### Go APIv1 bindings

The Go APIv1 bindings in [fabric-protos-go](https://github.com/hyperledger/fabric-protos-go) are deprecated and no longer supported. `v0.3.8` is the final APIv1-style release. Use [fabric-protos-go-apiv2](https://github.com/hyperledger/fabric-protos-go-apiv2) for all new development and migrations.

See [A new Go API for Protocol Buffers][apiv2] for details of the Go protocol buffers APIv1 and APIv2.

[Buf]: https://github.com/bufbuild/buf
[grpc]: https://grpc.io/docs/guides/
[protobuf]: https://github.com/protocolbuffers/protobuf/
[apiv2]: https://go.dev/blog/protobuf-apiv2
