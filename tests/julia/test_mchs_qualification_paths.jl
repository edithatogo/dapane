using Test

include(joinpath(@__DIR__, "..", "..", "providers", "mchs", "scripts", "julia_qualification_paths.jl"))
using .JuliaQualificationPaths: validated_candidate_subdir

@testset "MCHS qualification candidate subdirectory" begin
    @test validated_candidate_subdir() == "julia-binding"
    @test validated_candidate_subdir("julia-binding") == "julia-binding"
    @test validated_candidate_subdir("providers/mchs/julia-binding") == "providers/mchs/julia-binding"

    @testset "reject noncanonical or unrelated paths" begin
        for invalid in (
            "",
            ".",
            "..",
            "./julia-binding",
            "../julia-binding",
            "julia-binding/",
            "julia-binding/test",
            "providers/mchs/../julia-binding",
            "providers/mchs/./julia-binding",
            "providers/mchs//julia-binding",
            "providers/other/julia-binding",
            "/julia-binding",
            "/providers/mchs/julia-binding",
            "C:/providers/mchs/julia-binding",
            "C:\\providers\\mchs\\julia-binding",
            "providers\\mchs\\julia-binding",
            "~/julia-binding",
            " julia-binding",
            "julia-binding ",
            "julia-binding\n",
            "julia-binding\0",
        )
            @test_throws ArgumentError validated_candidate_subdir(invalid)
        end
    end
end
