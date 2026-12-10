# Catalog files of the Hubble Guide Star Catalog 1.2, split out of gsc so that
# gsc updates do not re-download ~220 MB. They never change: bump Release only
# if the packaging itself changes.
Name:       gsc-data
Version:    1.2
Release:    1%{?dist}
Summary:    Hubble Guide Star Catalog (GSC) 1.2 catalog files
# Copyright 1992 AURA, no explicit license (see COPYING.GSC)
License:    LicenseRef-GSC-AURA
URL:        https://github.com/ValNyz/gsc
# Originally https://cdsarc.u-strasbg.fr/viz-bin/nph-Cat/tar.gz?bincats/GSC_1.2 (gone, 404)
Source0:    https://github.com/ValNyz/gsc/releases/download/v%{version}/gsc-%{version}.tar.gz
Source1:    COPYING.GSC
BuildArch:  noarch

# Before 1.2-6 these files were owned by the gsc package itself
Conflicts:  gsc < 1.2-6

%description
The region files of the GSC 1.2 catalog (about 19 million objects), used by
the gsc query program, e.g. for the INDI CCD and guide simulators. The
architecture-dependent region indexes are shipped in the gsc package.

%prep
%setup -q -c -n gsc-data-%{version}
cp -p %{SOURCE1} .

%build
# nothing to build: original catalog files

%install
install -d -m 755 %{buildroot}%{_datadir}/GSC
for d in N[0-9][0-9][0-9][0-9] S[0-9][0-9][0-9][0-9]; do
    install -d -m 755 %{buildroot}%{_datadir}/GSC/$d
    install -m 644 $d/* %{buildroot}%{_datadir}/GSC/$d/
done

%files
%license COPYING.GSC
%dir %{_datadir}/GSC
%{_datadir}/GSC/[NS][0-9][0-9][0-9][0-9]/

%changelog
* Thu Dec 10 2026 Valentin Nyzam <valentin.nyzam@gmail.com> - 1.2-1
- Split the catalog files out of the gsc package.
