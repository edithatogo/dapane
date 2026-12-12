module JuliaQualificationPaths

export validated_candidate_subdir

"""Accept only the original or receiving repository's candidate package location."""
function validated_candidate_subdir(value::AbstractString="julia-binding")
    value in ("julia-binding", "providers/mchs/julia-binding") ||
        throw(ArgumentError("candidate subdirectory must be julia-binding or providers/mchs/julia-binding"))
    return String(value)
end

end
