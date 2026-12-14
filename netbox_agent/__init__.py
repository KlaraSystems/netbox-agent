try:
    from importlib.metadata import PackageNotFoundError, version
except ImportError:  # Python < 3.8
    from pkg_resources import DistributionNotFound as PackageNotFoundError
    from pkg_resources import get_distribution

    def version(name):
        return get_distribution(name).version

try:
    __version__ = version("netbox-agent")
except PackageNotFoundError:
    pass
