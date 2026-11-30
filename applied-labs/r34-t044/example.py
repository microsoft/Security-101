def negotiate_capabilities(client, server):
    return client & server


def invoke_capability(capability, negotiated, dispatch):
    if capability not in negotiated:
        raise PermissionError(f"Capability not negotiated: {capability}")
    return dispatch(capability)


if __name__ == "__main__":
    client = {"tools", "resources"}
    server = {"tools", "prompts"}
    negotiated = negotiate_capabilities(client, server)

    print("Client capabilities:", sorted(client))
    print("Server capabilities:", sorted(server))
    print("Negotiated capabilities:", sorted(negotiated))

    def dispatch(capability):
        return f"Dispatched: {capability}"

    print(invoke_capability("tools", negotiated, dispatch))

    try:
        invoke_capability("resources", negotiated, dispatch)
    except PermissionError as error:
        print("Rejected:", error)
