%global debug_package %{nil}

Name:    mtail
Version: 3.0.8
Release: 3%{?dist}
Summary: Extract metrics from application logs
License: ASL 2.0
URL:     https://github.com/google/%{name}

Source0: https://github.com/google/%{name}/releases/download/v%{version}/%{name}_%{version}_linux_amd64.tar.gz
Source1: %{name}.service
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Extract metrics from application logs to be exported into a timeseries database or timeseries calculator for alerting and dashboarding.

%prep
%setup -q -D -c %{name}

%build
/bin/true

%install
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
mkdir -p %{buildroot}%{_sysconfdir}/prometheus/%{name}.d
mkdir -p %{buildroot}%{_localstatedir}/log/%{name}

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %{_sysconfdir}/prometheus/%{name}.d
%dir %{_localstatedir}/log/%{name}

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 3.0.8-3
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Normalize changelog
* Tue Apr 14 2026 Ivan Garcia <igarcia@cloudox.org> - 3.0.8-2
- Initial packaging for the 3.0.8 branch
