%bcond_with perl_Data_Section_enables_extra_test
%bcond_with perl_Data_Section_enables_optional_test

Name:           perl-Data-Section
Version:        0.200008
Release:        1%{?dist}
Summary:        Read multiple hunks of data out of your DATA section
Summary(ru):    Чтение нескольких блоков данных из секции DATA

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Data-Section
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Data-Section-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Encode)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(MRO::Compat) >= 0.09
BuildRequires:  perl(Sub::Exporter) >= 0.979
BuildRequires:  perl(Test::FailWarnings)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(base)
BuildRequires:  perl(lib)
BuildRequires:  perl(strict)
BuildRequires:  perl(utf8)
BuildRequires:  perl(warnings)

%if %{with perl_Data_Section_enables_optional_test}
BuildRequires:  perl(CPAN::Meta) >= 2.120900
%endif

%if %{with perl_Data_Section_enables_extra_test}
BuildRequires:  perl(Test::Pod) >= 1.41
%endif

%description
Data::Section provides an easy way to access multiple named chunks of
line-oriented data in your module's DATA section. It was written to allow
modules to store their own templates, but probably has other uses.

%description -l ru
Data::Section предоставляет удобный способ доступа к нескольким именованным
«кусочкам» построчных данных, размещённых в секции DATA вашего модуля.
Изначально модуль писался для хранения собственных шаблонов внутри модулей,
но может быть полезен и в других сценариях.

%prep
%setup -q -n Data-Section-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%make_build test

%if %{with perl_Data_Section_enables_extra_test}
# RU: xt обычно содержит «авторские/расширенные» тесты.
# EN: xt usually contains author/extended tests.
%{make_build} test TEST_FILES="$(find xt -name '*.t' -print | sort | tr '\n' ' ')"
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.200008-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
