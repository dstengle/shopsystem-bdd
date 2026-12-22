"""The front end (decision 0231): its own check, `npm run check` in web/, passes: the types, the lint, the tests, and the
build the same as the one kept in the plugin's web/. The locked packages are installed first when they are missing or
older than the lock file (front_end_testing)."""
import front_end_testing


def test_the_front_end_passes_its_check(pytestconfig):
    front_end_testing.run(pytestconfig.rootpath / "web", "check")
