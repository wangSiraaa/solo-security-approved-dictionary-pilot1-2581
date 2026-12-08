from adp import Client, Compiler, Entry, NetworkTransport, Server, Signer, Verifier

signer = Signer.generate("local-fixture")
compiler = Compiler(signer)
server = Server()
catalog = [
    Entry("石桥", 0, "shi2 qiao2", "河上的桥"),
    Entry("石桥", 1, "shi2 qiao2", "节目里的地名"),
    Entry("石桥站", 0, "shi2 qiao2 zhan4", "站名"),
    Entry("绿灯", 0, "lv4 deng1", "灯名"),
]
server.load_snapshot(compiler.publish(1, catalog, "2026-01-01").snapshot_json())
client = Client(Verifier(signer.public_key_pem(), "local-fixture"))
found = client.fetch_all(NetworkTransport(server), "石桥", 1, want_version=1)
assert [entry.key for entry in found] == [
    ("石桥", 0), ("石桥", 1), ("石桥站", 0)
]
print("A narrow prefix run verifies both same-spelling senses across actual pages.")
