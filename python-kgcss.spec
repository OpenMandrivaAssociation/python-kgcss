Name:		python-kgcss
Version:	1.4.1
Release:	1
Summary:	CSS parser, object model and Selectors Level 4 matching
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/kovidgoyal/kgcss
Source0:	https://files.pythonhosted.org/packages/50/ef/1eec50f4a27f86d47897cd68fe6c2edee7b7192625cc935c6a8c1f90a12f/kgcss-%{version}.tar.gz

BuildSystem:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)

%description
kgcss parses CSS, keeps a mutable object model, serializes it, and
matches Selectors Level 4. The tokenizer and parser are a C99
extension. Calibre 9.20 uses it instead of css-parser.

%check
export PYTHONPATH=%{buildroot}%{python_sitearch}
%__python -c 'import kgcss; sheet = kgcss.parse_stylesheet("p.x { color: red }"); assert "red" in sheet.css_text'

%files
%doc README.md
%license LICENSE
%{python_sitearch}/kgcss
%{python_sitearch}/kgcss-%{version}.dist-info
