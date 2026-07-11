%global tl_name novabeamer-theme
%global tl_revision 79586

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	A flexible and customizable LaTeX theme for creating professional presentations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/themes/novabeamer-theme
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/novabeamer-theme.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/novabeamer-theme.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The NovaBeamer Theme is a LaTeX Beamer theme that offers customizable
color schemes, modern slide layouts, and enhanced title page
customization for creating elegant and professional presentations.

