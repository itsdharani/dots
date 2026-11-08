# Source this from ~/.bashrc after its interactive-shell guard:
#   source "$HOME/.config/ubuntu_conf/.config/bash/prompt.bash"
# This only sets the prompt; keep course environment variables and aliases in ~/.bashrc.

__sakura_bash_prompt() {
    local last_status=$?
    local reset='\[\e[0m\]'
    local plum='\[\e[48;2;168;124;176m\]'
    local mauve='\[\e[48;2;194;154;199m\]'
    local dark='\[\e[48;2;26;23;38m\]'
    local light='\[\e[38;2;240;226;232m\]'
    local dark_text='\[\e[38;2;26;23;38m\]'
    local path="${PWD/#$HOME/~}"
    local git_info='' branch=''

    if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
        branch=$(git symbolic-ref --quiet --short HEAD 2>/dev/null || printf 'detached')
        if [[ -n $(git status --porcelain --untracked-files=normal 2>/dev/null) ]]; then
            git_info=" $branch ✱"
        else
            git_info=" $branch"
        fi
    fi

    PS1="${plum}${dark_text}${plum} ${path} ${mauve}${plum}${dark_text}${mauve}  PES2UG24CS157 "
    if [[ -n $git_info ]]; then
        PS1+="${dark}${mauve}${light}${dark} ${git_info} ${reset}"
    else
        PS1+="${plum}${mauve}${reset}"
    fi
    PS1+="${plum}${reset}\n${light} "
    if (( last_status != 0 )); then
        PS1+="\[\e[1;38;2;229;161;179m\][${last_status}] ${reset}"
    fi
    PS1+="${light}\$ ${reset}"
}

PROMPT_COMMAND="${PROMPT_COMMAND:+$PROMPT_COMMAND; }__sakura_bash_prompt"
