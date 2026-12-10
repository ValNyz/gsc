## gsc 1.2 package for Fedora.

Virtual sky usable in Kstars and Ekos.

Available on copr:
```
sudo dnf copr enable valnyz/gsc 
sudo dnf install gsc
```

### Packages

- `gsc`: the `gsc` and `decode` programs and the region indexes generated at
  build time (architecture dependent), built from `gsc.spec`.
- `gsc-data`: the catalog files (noarch, ~220 MB), built from `gsc-data.spec`;
  pulled in automatically by `gsc` and almost never updated.

### License

The GSC 1.2 catalog and its original C programs are Copyright 1992 AURA, with no
explicit license (see [COPYING.GSC](COPYING.GSC)); the package declares
`LicenseRef-GSC-AURA`. The GPL v3 in [LICENSE](LICENSE) covers only the spec
file and the patches in this repository.
