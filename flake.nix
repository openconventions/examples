{
  description = "Open Conventions: examples";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { nixpkgs, ... }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAll (pkgs: {
        default = pkgs.mkShell {
          packages = [
            pkgs.git
            pkgs.gh
            # The pipelines of the bases: handbook.py, brand.py and ds.py need jsonschema,
            # brand.py renders PNG and PDF with rsvg-convert, ds.py runs Terrazzo on Node.js
            (pkgs.python3.withPackages (ps: [ ps.jsonschema ]))
            pkgs.librsvg
            pkgs.nodejs
            # Vendoring the releases (scripts/sync)
            pkgs.vendir
            # The check gate (scripts/check)
            pkgs.reuse
            pkgs.editorconfig-checker
            pkgs.markdownlint-cli2
            pkgs.lychee
            pkgs.typos
            pkgs.check-jsonschema
            pkgs.nixfmt
          ];
        };
      });
      formatter = forAll (pkgs: pkgs.nixfmt);
    };
}
