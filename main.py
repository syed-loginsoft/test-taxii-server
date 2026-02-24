from taxii2client.v21 import Server as ServerV21
from taxii2client.v20 import Server as ServerV20
from os import environ

def test_server(server, version):
    print(f"\n{'='*60}")
    print(f"Testing TAXII {version}")
    print(f"{'='*60}")

    # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526026
    # Server Discovery: Section 3.1
    print(f"Server title: {server.title}")

    # Test API roots
    # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526028
    # API Root: Section 3.2
    api_roots = list(server.api_roots)
    print(f"API roots found: {len(api_roots)}")

    for api_root in api_roots:
        # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526028
        # API Root Properties: Section 3.2.1
        print(f"  API Root: {api_root.title}")

        # Test collections
        # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526033
        # Collections: Section 3.3
        collections = list(api_root.collections)
        print(f"  Collections found: {len(collections)}")

        for collection in collections:
            # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526035
            # Collection Object: Section 3.3.1
            print(f"    Collection: {collection.title} ({collection.id})")

            # Test object retrieval
            # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526039
            # Objects Endpoint: Section 3.4
            try:
                response = collection.get_objects()
                print(f"      Objects returned: {len(response.get('objects', []))}")
            except Exception as e:
                print(f"      ERROR: {e}")

            # Test manifest
            # TAXII 2.1 Spec: https://docs.oasis-open.org/cti/taxii/v2.1/csprd02/taxii-v2.1-csprd02.html#_Toc16526037
            # Manifest Endpoint: Section 3.5
            try:
                manifest = collection.get_manifest()
                print(f"      Manifest entries: {len(manifest.get('objects', []))}")
            except Exception as e:
                print(f"      ERROR: {e}")

# Test with TAXII 2.1
try:
    server_v21 = ServerV21(environ["TAXII_SERVER"],
                           user=environ["TAXII_USER"], password=environ["TAXII_PASS"])
    test_server(server_v21, "2.1")
except Exception as e:
    print(f"TAXII 2.1 Error: {e}")

# Test with TAXII 2.0
try:
    server_v20 = ServerV20(environ["TAXII_SERVER"],
                           user=environ["TAXII_USER"], password=environ["TAXII_PASS"])
    test_server(server_v20, "2.0")
except Exception as e:
    print(f"TAXII 2.0 Error: {e}")

