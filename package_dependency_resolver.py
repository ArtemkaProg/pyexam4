def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []

    deps = {
        pkg: [d for d in dep_list if d in packages]
        for pkg, dep_list in packages.items()
    }

    installed = set()
    result = []

    while len(result) < len(deps):
        ready_now = sorted(
            pkg for pkg in deps
            if pkg not in installed and all(d in installed for d in deps[pkg])
        )

        if not ready_now:
            return []

        for pkg in ready_now:
            installed.add(pkg)
            result.append(pkg)

    return result
