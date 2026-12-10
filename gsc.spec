# 1992 K&R code: empty-paren prototypes are invalid in C23 (GCC 15 default, F42+)
%global optflags %{optflags} -std=gnu17

Name:       {{{ git_dir_name }}}
Version:    1.2
Release:    5%{?dist}
Summary:    Hubble Guide Star Catalog (GSC)
# Catalog and C programs: Copyright 1992 AURA, no explicit license (see COPYING.GSC).
# The spec file and patches themselves are GPL-3.0 (LICENSE in the git repository).
License:    LicenseRef-GSC-AURA

# Needed for local packaging (double percent signs): %%undefine _disable_source_fetch
URL:        https://github.com/ValNyz/gsc
VCS:        {{{ git_dir_vcs }}}
# Originally https://cdsarc.u-strasbg.fr/viz-bin/nph-Cat/tar.gz?bincats/GSC_1.2 (gone, 404)
Source0:    https://github.com/ValNyz/gsc/releases/download/v%{version}/%{name}-%{version}.tar.gz
Patch0:     Makefile.patch
Patch1:     decode.c.patch
Patch2:     get_head.c.patch
Patch3:     gsc.c.patch
Patch4:     to_d.c.patch
Patch5:     genreg.c.patch
Source1:    COPYING.GSC

BuildRequires: gcc

# gambit-c (Scheme compiler) also ships /usr/bin/gsc
Conflicts:  gambit-c

%description
The GSC 1.2 catalog from u-strasbg.fr

%prep
%setup -q -c %{name}-%{version}
%patch 0 -p0
%patch 1 -p0
%patch 2 -p0
%patch 3 -p0
%patch 4 -p0
%patch 5 -p0
cp -p %{SOURCE1} .

%build
cd src
%make_build

%install
cd src
%make_install

cd ..
rm -rf %{buildroot}/
mkdir -p -m 755 %{buildroot}%{_bindir} %{buildroot}%{_datadir}/GSC
install -D -m 755 bin/decode %{buildroot}%{_bindir}
install -D -m 755 bin/gsc %{buildroot}%{_bindir}
install -D -m 644 bin/regions* %{buildroot}%{_bindir}

install -D -m 644 regions* %{buildroot}%{_datadir}/GSC
for gsc_folder in N* S*; do
    install -D -m 755 -d %{buildroot}%{_datadir}/GSC/$gsc_folder
    install -m 644 $gsc_folder/* %{buildroot}%{_datadir}/GSC/$gsc_folder
done

%files
%license COPYING.GSC
%{_datadir}/GSC/*
%{_bindir}/*


%changelog
{{{ git_dir_changelog }}}

* Thu Dec 10 2026 Valentin Nyzam <valentin.nyzam@gmail.com> - 1.2-5
- License is LicenseRef-GSC-AURA, not GPLv3: the catalog and its programs are
  Copyright 1992 AURA with no explicit license; ship COPYING.GSC

* Thu Dec 10 2026 Valentin Nyzam <valentin.nyzam@gmail.com> - 1.2-4
- Restore Conflicts: gambit-c, which also ships /usr/bin/gsc

* Thu Dec 03 2026 Valentin Nyzam <valentin.nyzam@gmail.com> - 1.2-3
- Build with -std=gnu17: K&R prototypes break under GCC 15's C23 default (F42+)
- Source0 now a GitHub release mirror: the CDS URL is gone

* Sun Aug 18 2024 Valentin Nyzam <valentin.nyzam@gmail.com>
- Fix compilation error on newest gcc. Work up to Fedora 41.

* Thu Nov  5 2020 Jim Howard <jh.xsnrg@gmail.com>
- updated to build directly

* Sun Jul  6 2014 Christian Dersch <chrisdersch@gmail.com>
- initial build
